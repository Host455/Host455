from PIL import Image, ImageFilter, ImageDraw, ImageFont
from pathlib import Path
import numpy as np
import json
import math
import sys
from functools import lru_cache

root = Path(__file__).resolve().parent
W,H = 1280,460
pts = json.loads((root/'paths.json').read_text())
suffix = '175'
fonts=Path(sys.argv[1]).resolve()
display = fonts/'space-grotesk/SpaceGrotesk_700Bold.ttf'
sub = fonts/'space-grotesk/SpaceGrotesk_400Regular.ttf'
mono = fonts/'dm-mono/DMMono_400Regular.ttf'

Y,X = np.mgrid[:H,:W].astype('float32')
def smooth(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)

def image(v):
    return Image.fromarray(np.clip(v+.5,0,255).astype('uint8'))

def arr(v):
    return np.asarray(v,dtype='float32')

def spot(x,y,w,h):
    return np.exp(-((X-x)/w)**2-((Y-y)/h)**2)[:,:,None]

def make_source(mode):
    pic=Image.open(root/f'{mode}-{suffix}.png').convert("RGB").resize((W,H),Image.Resampling.LANCZOS)
    col=arr(pic)
    # Preserve the hardware highlights while reducing the light on the floor.
    col = col * (1-.55*spot(1272,460,233,150))
    col = col * (.88+.15*smooth((col.max(2)-60)/115)[:,:,None])
    col = col + [2,3,7]
    lights = image(np.clip(col-119,0,255)*1.6)
    col += arr(lights.filter(ImageFilter.GaussianBlur(5)))*.26
    col += arr(lights.filter(ImageFilter.GaussianBlur(17)))*.54
    col += spot(875,132,238,103)*[1,13,14] if mode=='primary' else spot(875,324,238,126)*[10,4,22]
    col += spot(1090,60,211,124)*[5,8,17]
    blend=smooth((X-432)/199)[:,:,None]
    # Leave equal space in the GIF palette for each shade of the dark backdrop.
    return np.array([6,12,29])*(1-blend)+col*blend

a,b=make_source("primary"), make_source("backup")
# Keep reflected light on the components. Stabilize barely visible floor noise.
diff = np.abs(a-b).max(axis=2)[...,None]
average = (a+b)/2.
changing = smooth((diff-9)/24)
a,b=(average+(v-average)*changing for v in (a,b))
mint=(90,255,216)
lilac=(196,160,255)
coral=(255,151,120)
paper=(244,249,255)
def copy_layer(code):
    factor=3
    v=Image.new('RGBA',(W*factor,H*factor))
    draw=ImageDraw.Draw(v)
    def label(text, x, y, font, size, color, tracking=0):
        f=ImageFont.truetype(str(font),size*factor)
        box=f.getbbox(text)
        left=x*factor-box[0]
        top=y*factor-box[1]
        if not tracking:
            draw.text((left,top),text,font=f,fill=color)
            return
        for i,c in enumerate(text):
            draw.text((left+f.getlength(text[:i])+i*tracking*factor,top),c,font=f,fill=color)
    def poly(coords,fill):
        draw.polygon([(x*factor,y*factor) for x,y in coords],fill=fill)
    def rect(x,y,w,h,r,fill):
        draw.rounded_rectangle((x*factor,y*factor,(x+w)*factor,(y+h)*factor),radius=r*factor,fill=fill)
    # An original terminal mark beside the public GitHub handle.
    poly([(65,55),(74,55),(88,69),(74,83),(65,83),(79,69)],mint)
    poly([(87,78),(107,78),(103,83),(83,83)],mint)
    label('HOST455',123,59,mono,27,mint,3.9)
    label('Jils Roy',57,109,display,135,paper,-4.5)
    label('Infrastructure & security',62,253,sub,36,(194,211,236),-.35)
    rect(64,321,427,1,0,(60,80,117))
    label('IPv4 failover',62,353,mono,25,(195,215,242),-.5)
    rect(276,353,1,26,0,(68,89,123))
    tone = [mint,coral,lilac][code]
    label(['A active','A offline','B active'][code],328,355,display,29,tone,-.4)
    rect(299,359,14,14,7,tone)
    return v.resize((W,H),Image.Resampling.LANCZOS)

layers=[copy_layer(i) for i in range(3)]
@lru_cache(maxsize=20)
def base_frame(a_on,b_on,code):
    quiet = np.minimum(a,b)
    bg=quiet+(a-quiet)*a_on+(b-quiet)*b_on
    col=[mint,coral,lilac][code]
    bg+=spot(306,366,15,15)*np.array(col)*.22
    if code==1:
        bg += spot(892,85,78,45)*[100,14,0]
    im=image(bg)
    im.paste(layers[code],mask=layers[code].getchannel('A'))
    return im

def patch(area,xc,yc,r,tint,power=.48):
    ax=max(0,int(xc-r*2.3))
    ay=max(0,int(yc-r*2.3))
    bx=min(W,int(xc+r*2.3)+1)
    by=min(H,int(yc+r*2.3)+1)
    u=area[ay:by,ax:bx]
    g=np.exp(-((X[ay:by,ax:bx]-xc)**2+(Y[ay:by,ax:bx]-yc)**2)/r**2)
    u+=g[...,None]*np.asarray(tint)*power

def packet(area,route,idx,q,strength):
    # Follow each projected conduit until it meets the edge of the chassis.
    start,stop=np.array(pts[route+str(idx)])
    lo,hi={'A0':(.135,.97),'A1':(.03,.855),'B0':(.035,.823),'B1':(.177,.965)}[route+str(idx)]
    p0=(1-lo)*start+lo*stop
    p1=(1-hi)*start+hi*stop
    tint = np.array([20,248,215] if route=='A' else [155,81,255],dtype='float32')
    if not -.13<q<1.35 or strength<=0:
        return
    tilt=(p1-p0)/np.linalg.norm(p1-p0)
    position = p0+(p1-p0)*q
    left,top=(np.minimum(p0,p1)-38).astype(int)
    right,bottom=(np.maximum(p0,p1)+38).astype(int)
    view=area[top:bottom,left:right]
    xx=X[top:bottom,left:right]
    yy=Y[top:bottom,left:right]
    px=xx-position[0]
    py=yy-position[1]
    d=px*tilt[0]+py*tilt[1]
    cross=px*tilt[1]-py*tilt[0]
    pos=(xx-p0[0])*tilt[0]+(yy-p0[1])*tilt[1]
    gate=smooth((pos+9)/15)*smooth((np.linalg.norm(p1-p0)+7-pos)/12)*strength
    # Short coloured tail, travelling white core and a restrained transverse flare.
    glow=np.exp(-(d/21)**2-(cross/18)**2)
    trail=np.exp(-(d/np.where(d<0,28.,6.5))**2-(cross/6.5)**2)
    ball=np.exp(-(d*d+cross*cross)/36)
    view+=((glow*.69+trail*.87)*gate)[...,None]*tint
    view+=((ball*1.68 + .28*np.exp(-(py/1.15)**2-(px/26)**2))*gate)[...,None]*255

def frame(i):
    # Each cycle follows one lookup in the public route-selection lab.
    if i<60:
        aw,bw=1.,0.
        code=0
    elif i<72:
        aw,bw=max(0,(63-i)/4),max(0,(i-68)/4)
        code=1
    elif i<132:
        aw,bw=0.,1.
        code=2
    else:
        aw=(i-131)/6
        bw=1-aw
        code=0 if aw>.5 else 2
    area=arr(base_frame(aw,bw,code))
    route='A' if code==0 else 'B'
    if code!=1:
        time=(i if code==0 else i-72)
        phase=((time+4)%30)/30
        strength=(aw if code==0 else bw)
        tint=(38,244,195) if code==0 else (204,134,255)
        packet(area,route,0,phase*2.52,strength)
        packet(area,route,1,(phase-.5)*2.52,strength)
        # Pulses correspond to receipt at a next hop, then at the server.
        relay=math.exp(-((phase-.43)/.10)**2)*strength
        end=math.exp(-((phase-.90)/.08)**2)*strength
        x,y=pts[route]
        patch(area,x,y,38,tint,relay*.58)
        patch(area,x,y+45,38,tint,relay*.32)
        patch(area,1109,211,38,tint,end*.59)
        patch(area,306,366,11,tint,relay*.57)
    else:
        patch(area,892,83,36,coral,.64*math.sin((i-60)*math.pi/12))
    return image(area)

total=138
if __name__=='__main__':
    # One palette stabilizes unchanged pixels and keeps consecutive frames small.
    samples=[frame(i) for i in (0,7,15,19,23,63,73,82,93,97,134)]
    small=Image.new('RGB',(W, H*len(samples)))
    for j,pic in enumerate(samples):
        small.paste(pic,(0,j*H))
    pal=small.quantize(colors=218,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    colors=pal.getpalette()[:218*3]
    for c in [paper, mint, lilac, coral, (195,215,242), (194,211,236),
              (247,190,157), (248,98,54),(177,60,52),(125,31,40),
              (74,23,37), (114,58,53), (66,44,53), (88,65,96),
              (126,100,136), (149,86,88),(198,108,94), (204,140,121),
              (117,78,112)]:
        colors.extend(c)
    tint=8.5*spot(385,488,229,139)[:,:,0]-9.4*spot(25,5,321,209)[:,:,0]
    tint*=1-smooth((X-366)/146)
    shade=np.clip(np.round(tint),-9,8).astype('int16')
    sky_start = len(colors)//3
    for j in range(-9,9):
        colors.extend((6+round(j*.65),12+round(j*.3),29+j) if j>=0 else
                      (6-round(j*.14),12-j,29-j))
    pal.putpalette(colors)
    rgb=np.asarray(colors+colors[:3],dtype=np.int16).reshape(-1,3)
    frames=[]
    durations=[]
    prev=None
    for i in range(total):
        if i in (60,62,69,71,132,134,136):
            durations[-1]+=60
            continue
        pic=frame(i)
        q=pic.quantize(palette=pal,dither=Image.Dither.NONE)
        indices=np.array(q)
        clear=(X<512)&(np.asarray(pic)[:,:,2]==29)&(np.asarray(pic)[:,:,1]==12)
        indices[clear]=sky_start+9+shade[clear]
        if prev is not None:
            changed=np.nonzero(indices!=prev)
            old=prev[changed]
            new=indices[changed]
            use_previous=np.abs(rgb[old]-rgb[new]).max(axis=1)<12
            indices[changed]=np.where(use_previous,old,new)
        q=Image.fromarray(indices)
        q.putpalette(colors)
        prev=indices
        frames.append(q)
        durations.append(60)
        if i == 3:
            q.save(root/'failover-still.png',optimize=True)
    frames[0].save(root/'Host455-IPv4-Failover.gif',save_all=True,
        append_images=frames[1:],optimize=True,duration=durations,loop=0,disposal=1)
