"""Build four profile links with subtle motion. No live measurements."""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
S = 2
W, H = 760, 246
PAPER = (243, 249, 255)
CASES = [
    ("windows", "WINDOWS SERVER", "Active Directory", "Domain joins, DNS & policy", (122, 192, 255)),
    ("linux", "LINUX ADMINISTRATION", "Linux Health Audit", "Disk space & inode pressure", (87, 248, 206)),
    ("route", "NETWORK OPERATIONS", "IPv4 Route Failover", "Route metrics & backup paths", (255, 193, 112)),
    ("soc", "SECURITY OPERATIONS", "Auth Log Triage", "Windows & SSH sign-ins", (188, 156, 255)),
]

def mix(a, b, f):
    return tuple(round(x + (y - x)*f) for x, y in zip(a, b))

def draw_case(case, fonts, t):
    name, area, title, detail, accent = case
    bold = fonts / "space-grotesk/SpaceGrotesk_700Bold.ttf"
    body = fonts / "space-grotesk/SpaceGrotesk_400Regular.ttf"
    mono = fonts / "dm-mono/DMMono_400Regular.ttf"
    bg = (7, 14, 32)
    deep = mix(bg, accent, .20)
    rim = mix(bg, accent, .61)
    highlight = mix(accent, PAPER, .60)
    shade = mix(bg, accent, .085)
    img = Image.new("RGB", (W*S,H*S), bg)
    d = ImageDraw.Draw(img)
    def box(coords):
        return [round(c*S) for c in coords]
    def poly(points, fill):
        d.polygon([box(point) for point in points],fill)
    def line(points, fill, width=2):
        d.line([box(point) for point in points], fill, width*S, joint="curve")
    def dot(x,y,r,col):
        d.ellipse(box((x-r,y-r,x+r,y+r)), fill=col)
    def word(x,y,text,font,size,color):
        face=ImageFont.truetype(str(font),size*S)
        assert face.getlength(text) < 503*S
        d.text((x*S,y*S),text,font=face,fill=color,anchor="lt")
    def board(x,y,r,h,lit):
        a,b,c,e=(x-r,y),(x,y-r*.46),(x+r,y),(x,y+r*.46)
        u,v,w=(a[0],a[1]+h),(x,e[1]+h),(c[0],c[1]+h)
        poly((a,e,v,u),mix(bg,accent,.12))
        poly((e,c,w,v),mix(bg,accent,.21))
        line((u,v,w),mix(deep,accent,lit),3)
        poly((a,b,c,e),mix(bg,accent,.21+.14*lit))
        line((a,b,c,e,a),mix(rim,highlight,lit),2)
        for i in range(3):
            dx=r*(.2+.12*i)
            dot(x-r+dx, y+h*.51+dx*.46,1.9,accent if i==0 else rim)
    for x in range(510, W, 16):
        for y in range(12,H,16):
            dot(x,y,.85,mix(bg,accent,.20 if (x+y)%3 else .36))
    d.rounded_rectangle(box((1,1,W-2,H-2)),radius=18*S,outline=deep,width=2*S)
    d.rounded_rectangle(box((36,39,64,45)),radius=3*S,fill=accent)
    word(79,32,area,mono,25,accent)
    word(34,87,title,bold,52,PAPER)
    word(36,170,detail,body,31,(195,211,233))
    cx,cy=635,121
    phase=(t+.125)%1
    glow=Image.new("RGB",img.size)
    gd=ImageDraw.Draw(glow)
    gd.ellipse(box((559,54,711,203)),fill=mix((0,0,0),accent,.12))
    if name=="windows":
        # A directory tree with three child objects.
        line(((cx,73),(cx,117)),accent,3)
        line(((cx-68,147),(cx-68,117),(cx+68,117),(cx+68,147)),rim,3)
        line(((cx,117),(cx,147)),rim,3)
        branch=int(phase*3)
        dx=(branch-1)*68
        line(((cx,117),(cx+dx,117),(cx+dx,147)),accent,3)
        board(cx,69,47,15,.76)
        for i in range(3):
            board(cx+(i-1)*68,152,29,12,1 if i==branch else .09)
        ax=cx+dx
        ay=146
    elif name=="linux":
        for i in range(3):
            pulse=.55+.45*math.cos(2*math.pi*(phase-i/3))
            board(cx,150-i*37,79,18,pulse)
        # A small filesystem activity line.
        line(((cx-48,76),(cx-28,76),(cx-17,66),(cx,88),
              (cx+18,61),(cx+27,76),(cx+46,76)),highlight,4)
        ax=cx-25
        ay=106+37*(2-int(phase*3))
    elif name=="route":
        for i in range(2):
            mid=cy+(-55 if i==0 else 55)
            a=(cx-76,cy)
            b=(cx,mid)
            c=(cx+76,cy)
            active=i==int(phase*2)
            line((a,b,c),accent if active else rim,4 if active else 2)
            board(cx,mid-4,30,10,.9 if active else .08)
            if active:
                part=(phase*2)%1
                ax=cx-76+152*part
                ay=cy+(mid-cy)*(1-abs(2*part-1))
        for x in [cx-76,cx+76]:
            board(x,cy-6,22,9,.5)
        dot(ax,ay,7,highlight)
    else:
        for r in (80,54,27):
            d.ellipse(box((cx-r,cy-r,cx+r,cy+r)),outline=rim if r==80 else deep,width=S*2)
        for dx,dy in ((0,80),(80,0)):
            line(((cx-dx,cy-dy),(cx+dx,cy+dy)),deep,2)
        for i in range(13):
            q=phase*2*math.pi - .04*(12-i)
            ax,ay=cx+78*math.sin(q),cy-78*math.cos(q)
            line(((cx,cy),(ax,ay)),mix(shade,rim,i/24),4)
        line(((cx,cy),(ax,ay)),accent,3)
        for dx,dy in ((-37,12),(22,-43),(43,29)):
            dot(cx+dx,cy+dy,10,deep)
            dot(cx+dx,cy+dy,5,highlight)
    gd.ellipse(box((ax-14,ay-14,ax+14,ay+14)),fill=mix((0,0,0),accent,.92))
    from PIL import ImageChops
    img=ImageChops.add(img,glow.filter(ImageFilter.GaussianBlur(11*S)))
    return img.resize((W,H),Image.Resampling.LANCZOS)

def build(case,fonts):
    frames=[draw_case(case,fonts,i/48) for i in range(48)]
    sample=Image.new('RGB',(W,6*H))
    for i in range(6):
        sample.paste(frames[i*8],(0,i*H))
    pal=sample.quantize(170)
    frames=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
    name=case[0]
    frames[0].save(HERE/f"{name}.png",optimize=True)
    frames[0].save(HERE/f"{name}.gif",save_all=True,append_images=frames[1:],
                   duration=100,loop=0,disposal=1,optimize=True)

if __name__=="__main__":
    for case in CASES:
        build(case,Path(sys.argv[1]).resolve())
