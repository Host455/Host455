#!/usr/bin/env python3
"""Build the original Host455 profile animation assets with Pillow.

Inputs: a dated, public-only contribution snapshot. No network, tokens or GitHub
Actions permissions are used. Artwork is decorative; contribution values are
from the supplied snapshot, not generated or estimated.
"""
from __future__ import annotations
import calendar
import json
import math
from datetime import date, timedelta
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = 1120
DARK = "#07121f"
PANEL = "#0c1e2d"
GRID = "#183143"
LINE = "#264657"
TEXT = "#e5f3f4"
MUTED = "#91aebc"
TEAL = "#43e7c3"
BLUE = "#71b8ff"
VIOLET = "#c2a3ff"
GOLD = "#f2be72"
PINK = "#e98cb2"
FONT = Path("/usr/share/fonts/truetype/dejavu")


def font(size: int, weight: str = "regular", mono: bool = False):
    filename = ("DejaVuSansMono" if mono else "DejaVuSans") + ("-Bold" if weight == "bold" else "") + ".ttf"
    # Pillow's own font lookup also works on systems that have DejaVu installed.
    path = FONT / filename
    return ImageFont.truetype(str(path if path.is_file() else filename), size)


def rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def blend(a: str, b: str, t: float) -> tuple[int, int, int]:
    return tuple(round(x + (y - x) * max(0, min(1, t))) for x, y in zip(rgb(a), rgb(b)))


def gradient(width: int, height: int, left=DARK, right="#0e1d32"):
    im = Image.new("RGB", (width, height), left)
    d = ImageDraw.Draw(im)
    for y in range(height):
        d.line((0, y, width, y), fill=blend(left, right, y / max(1, height - 1)))
    return im


def panel_base(width: int, height: int, *, grid=False):
    im = gradient(width, height)
    d = ImageDraw.Draw(im)
    if grid:
        for x in range(16, width, 32):
            d.line((x, 1, x, height - 2), fill="#102333")
        for y in range(16, height, 32):
            d.line((1, y, width - 2, y), fill="#102333")
    d.rounded_rectangle((2, 2, width - 3, height - 3), radius=13, outline="#294859", width=2)
    for x, y, sx, sy in [(9, 9, 1, 1), (width-10, 9, -1, 1), (9, height-10, 1, -1), (width-10, height-10, -1, -1)]:
        d.line((x, y, x + 16*sx, y), fill=TEAL, width=2)
        d.line((x, y, x, y + 10*sy), fill=TEAL, width=2)
    return im


def text(d, xy, value, size, fill=TEXT, *, weight="regular", mono=False, anchor=None):
    d.text(xy, value, font=font(size, weight, mono), fill=fill, anchor=anchor)


def pill(d, x, y, label, color=TEAL, *, size=17, pad=14, height=32):
    f=font(size, "bold", True)
    width=round(d.textlength(label, font=f))+pad*2
    d.rounded_rectangle((x, y, x+width, y+height), radius=height//2,
                        fill=blend(PANEL, color, .11), outline=blend(LINE, color, .52), width=1)
    text(d, (x+width/2, y+height/2), label, size, color, weight="bold", mono=True, anchor="mm")
    return width


def save_gif(name, frames, durations=90, colors=96):
    # A shared adaptive palette avoids a changing color palette between frames.
    sample = Image.new("RGB", (frames[0].width, frames[0].height * min(8, len(frames))))
    for i, index in enumerate([round(k*(len(frames)-1)/max(1,min(8,len(frames))-1)) for k in range(min(8,len(frames)))]):
        sample.paste(frames[index], (0, i*frames[0].height))
    palette=sample.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    converted=[f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    converted[0].save(HERE/name, save_all=True, append_images=converted[1:],
                     duration=durations, loop=0, optimize=True, disposal=1)


def draw_network_panel(base, t):
    im=base.copy()
    d=ImageDraw.Draw(im)
    # Original geometric server / packet illustration. No external images.
    cx,cy=869,170
    for r in (70,100,130):
        d.ellipse((cx-r,cy-r,cx+r,cy+r), outline="#1b3a4e",width=1)
    # Trace paths with softly moving packets.
    nodes=[(660,72),(778,66),(1047,82),(660,246),(1046,251),(989,304)]
    paths=[[(660,72),(700,72),(750,119),(782,119)],
           [(778,66),(778,91),(814,127)],
           [(1047,82),(1007,82),(961,128),(957,139)],
           [(660,246),(710,246),(761,210),(782,210)],
           [(1046,251),(1008,251),(950,209)],
           [(989,304),(989,264),(934,225)]]
    for i,p in enumerate(paths):
        d.line(p,fill="#254e65",width=2)
        # Move along polyline proportionally to segment length.
        lens=[math.dist(a,b) for a,b in zip(p,p[1:])]
        length=sum(lens)
        u=((t+i*.139)%1)*length
        a,b=p[0],p[1]
        for k,L in enumerate(lens):
            a,b=p[k:k+2]
            if u<=L: break
            u-=L
        f=u/max(L,1)
        px,py=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
        d.ellipse((px-6,py-6,px+6,py+6),fill="#1c514f")
        d.ellipse((px-3,py-3,px+3,py+3),fill=TEAL if i%2==0 else BLUE)
        nx,ny=nodes[i]
        pulse=(1+math.sin(2*math.pi*(t+i*.12)))/2
        d.ellipse((nx-8,ny-8,nx+8,ny+8),fill=blend(PANEL,TEAL,.05+.17*pulse),outline=blend(LINE,TEAL,.4+.4*pulse),width=1)
        d.ellipse((nx-2,ny-2,nx+2,ny+2),fill=TEAL)
    # Stacked server modules with status indicators.
    d.rounded_rectangle((786,106,947,232),radius=11,fill="#0a1a27",outline="#438897",width=2)
    for i in range(3):
        y=118+i*35
        d.rounded_rectangle((799,y,934,y+27),radius=4,fill="#142f41",outline="#3b586b")
        for k in range(5):
            d.line((814+k*7,y+9,814+k*7,y+18),fill="#6a8c9e",width=2)
        for k in range(3):
            p=(1+math.sin(2*math.pi*(t*2+k*.12+i*.21)))/2
            d.ellipse((899+k*9,y+10,905+k*9,y+16),fill=blend("#264656",TEAL,p))
    # Orbit ring with direction markers; one traversal each loop.
    theta=2*math.pi*t
    for rad,ang,col in[(112,theta,BLUE),(132,-theta+.75,VIOLET)]:
        px=cx+rad*math.cos(ang);py=cy+rad*math.sin(ang)*.55
        d.ellipse((px-4,py-4,px+4,py+4),fill=col)
    # Tiny status labels.
    text(d,(644,51),"IDENTITY",13,MUTED,mono=True)
    text(d,(1030,61),"NET",13,MUTED,mono=True)
    text(d,(638,259),"LINUX",13,MUTED,mono=True)
    text(d,(1000,264),"LOGS",13,MUTED,mono=True)
    return im


def hero():
    h=330
    base=panel_base(W,h,grid=True)
    d=ImageDraw.Draw(base)
    # Left identity block, deliberately clean and high contrast.
    d.rectangle((18,18,594,311),fill="#091522")
    d.line((28,28,28,302), fill="#31656c", width=3)
    d.ellipse((49,37,59,47),fill=TEAL)
    text(d,(69,31),"HOST455  //  TECHNICAL PORTFOLIO",17,TEAL,weight="bold",mono=True)
    text(d,(48,68),"JILS ROY",69,TEXT,weight="bold")
    text(d,(51,155),"SYSTEMS  /  NETWORKS  /  SECURITY",22,TEAL,weight="bold",mono=True)
    text(d,(51,194),"Cyber Forensics Graduate",25,TEXT,weight="bold")
    text(d,(51,230),"IT infrastructure  •  SecOps  •  Automation",19,MUTED)
    x=51
    for label,color in [("AUTHORIZED LABS",TEAL),("REPRODUCIBLE",BLUE),("DEFENSIVE",VIOLET)]:
        x+=pill(d,x,270,label,color,size=13,pad=10,height=29)+8
    d.line((612,27,612,303),fill="#2a495b",width=2)
    text(d,(632,27),"NETWORK / OPERATIONS",14,MUTED,weight="bold",mono=True)
    text(d,(1076,313),"LAB VISUAL",11,MUTED,mono=True,anchor="rs")
    frames=[draw_network_panel(base,i/48) for i in range(48)]
    save_gif("banner.gif",frames,100,112)


def typing():
    h=73
    base=panel_base(W,h)
    d=ImageDraw.Draw(base)
    d.ellipse((19,31,29,41),fill=TEAL)
    text(d,(42,36),"jils@lab:~$",25,BLUE,weight="bold",mono=True,anchor="lm")
    d.line((244,13,244,h-14),fill=LINE,width=2)
    phrases=[
        "Learning Windows Server & Active Directory",
        "Building Linux and network support labs",
        "Exploring SOC and defensive AI automation"
    ]
    frames=[]; duration=[]
    def make(s,show_cursor):
        im=base.copy();dr=ImageDraw.Draw(im)
        x,y=263,36
        text(dr,(x,y),s,26,TEAL,mono=True,anchor="lm")
        if show_cursor:
            px=x+dr.textlength(s,font=font(26,mono=True))+5
            dr.rectangle((px,23,px+13,48),fill=TEAL)
        return im
    # The first frame is meaningful for browsers that suppress animations.
    for i,phrase in enumerate(phrases):
        if i==0:
            frames.append(make(phrase,True));duration.append(1200)
        else:
            for j in range(0,len(phrase)+1,2):
                frames.append(make(phrase[:j],True));duration.append(65)
            frames.append(make(phrase,True));duration.append(1300)
        frames.append(make(phrase,False));duration.append(350)
        for j in range(len(phrase)-3,0,-4):
            frames.append(make(phrase[:j],True));duration.append(40)
        frames.append(make("",True));duration.append(150)
    for j in range(0,len(phrases[0])+1,2):
        frames.append(make(phrases[0][:j],True));duration.append(65)
    save_gif("typing.gif",frames,duration,64)


def divider():
    frames=[]; h=20
    for i in range(36):
        im=Image.new("RGB",(W,h),DARK);d=ImageDraw.Draw(im)
        d.line((13,10,W-14,10),fill="#214858",width=2)
        d.line((18,10,160,10),fill="#4b8e91",width=2)
        d.line((W-160,10,W-18,10),fill="#6373a5",width=2)
        pos=160+(W-320)*i/35
        for x in range(max(16,round(pos)-78),min(W-16,round(pos)+78)):
            alpha=max(0,1-abs(x-pos)/78)
            d.line((x,8,x,12),fill=blend("#214858",TEAL,alpha),width=1)
        for bx in [12,W-13]:
            d.polygon([(bx,5),(bx+5,10),(bx,15),(bx-5,10)],fill=BLUE)
        frames.append(im)
    save_gif("divider.gif",frames,95,48)


def read_snapshot():
    s=json.loads((HERE/"activity-snapshot.json").read_text())
    if s["account"]!="Host455" or s["private_contributions_included"] is not False:
        raise ValueError("Public Host455 snapshot required")
    start,end=map(date.fromisoformat,(s["calendar_start"],s["calendar_end"]))
    days=[start+timedelta(days=i) for i in range((end-start).days+1)]
    values={date.fromisoformat(k):v for k,v in s["daily_counts"].items()}
    if len(days) not in (365,366) or any(k not in days or type(v) is not int or v<=0 for k,v in values.items()):
        raise ValueError("Expected a one-year contribution calendar of positive count entries")
    if sum(values.values())!=s["displayed_total"]:
        raise ValueError("Daily counts must agree with the recorded GitHub total")
    # Streaks use calendar days and end on latest calendar day; no grace-period
    # assumption or projected activity. Dates follow GitHub calendar UTC.
    streak=longest=0
    for day in days:
        streak=streak+1 if values.get(day,0)>0 else 0
        longest=max(longest,streak)
    return s,days,values,streak,longest


def stats(s, days, v, current, longest):
    h=250
    im=panel_base(W,h)
    d=ImageDraw.Draw(im)
    text(d,(28,25),"GITHUB ACTIVITY  //  PUBLIC SNAPSHOT",23,TEAL,weight="bold",mono=True)
    text(d,(W-28,26),"AS OF "+s["captured_date_utc"],15,MUTED,mono=True,anchor="ra")
    labels=[("PUBLIC REPOS",s["public_repositories"],"Repository search",BLUE),
            ("CONTRIBUTIONS",s["displayed_total"],"Last 365 days",TEAL),
            ("CURRENT STREAK",current,"Calendar days",VIOLET),
            ("LONGEST STREAK",longest,"Within this calendar",GOLD)]
    for i,(lab,n,desc,col) in enumerate(labels):
        x=25+i*270
        d.rounded_rectangle((x,68,x+260,196),radius=12,fill="#102435",outline="#305266",width=1)
        d.rectangle((x+1,83,x+4,181),fill=col)
        text(d,(x+18,82),lab,16,col,weight="bold",mono=True)
        text(d,(x+18,108),str(n),48,TEXT,weight="bold")
        text(d,(x+18,173),desc,15,MUTED)
    text(d,(28,217),"Source: GitHub calendar with private contributions off. Dated snapshot, not a live counter.",16,MUTED)
    im.save(HERE/"stats.png",optimize=True)


def level(n):
    if n==0:return 0
    if n==1:return 1
    if n<=2:return 2
    if n<=4:return 3
    return 4


COLS=["#163041","#264e61","#3e8093","#42b6b7","#43e7c3"]


def snake(s,days,v,*_):
    h=234
    im=panel_base(W,h)
    d=ImageDraw.Draw(im)
    text(d,(24,19),"CONTRIBUTION SNAKE  //  PACKET TRACE",22,TEAL,weight="bold",mono=True)
    text(d,(W-24,22),s["captured_date_utc"]+"  •  PUBLIC",15,MUTED,mono=True,anchor="ra")
    X,Y,S=46,68,19
    offset=(days[0].weekday()+1)%7
    # Use month labels on the first column that contains a date in that month.
    months=set()
    for i,dt in enumerate(days):
        c,r=divmod(i+offset,7)
        key=(dt.year,dt.month)
        if key not in months:
            months.add(key)
            text(d,(X+c*S,48),calendar.month_abbr[dt.month],12,MUTED,mono=True)
    valid={}
    for i,dt in enumerate(days):
        c,r=divmod(i+offset,7)
        valid[(c,r)]=dt
    path=[]
    for c in range((offset+len(days)+6)//7):
        rr=range(7) if c%2==0 else range(6,-1,-1)
        path.extend((c,r) for r in rr if (c,r) in valid)
    assert len(path)==len(days) and len(set(path))==len(days)
    # Calendar rows and explicit status in text; animation doesn't mutate stats.
    for i,lab in enumerate(["Su","Mo","Tu","We","Th","Fr","Sa"]):
        text(d,(18,Y+i*S+7),lab,10,MUTED,mono=True,anchor="lm")
    text(d,(26,216),f"{s['displayed_total']} contributions  •  {len(v)} active days  •  animation follows the observed calendar",12,MUTED,mono=True,anchor="lm")
    frames=[]; durs=[]
    def at(step):
        frame=im.copy();dr=ImageDraw.Draw(frame)
        visited=set(path[:step+1])
        for (c,r),dt in valid.items():
            x,y=X+c*S,Y+r*S
            col=COLS[level(v.get(dt,0))]
            if (c,r) in visited and v.get(dt,0)>0:
                dr.rounded_rectangle((x,y,x+15,y+15),radius=3,fill="#183747",outline=col,width=1)
            else:
                dr.rounded_rectangle((x,y,x+15,y+15),radius=3,fill=col)
        if step>=0:
            for k in range(max(0,step-8),step+1):
                c,r=path[k];x,y=X+c*S,Y+r*S
                f=(k-max(0,step-8))/max(1,step-max(0,step-8))
                dr.rounded_rectangle((x-1,y-1,x+16,y+16),radius=5,fill=blend("#6c52c7",TEAL,f))
            c,r=path[step];x,y=X+c*S,Y+r*S
            dr.ellipse((x+3,y+4,x+6,y+7),fill="#061821")
            dr.ellipse((x+10,y+4,x+13,y+7),fill="#061821")
        return frame
    frames.append(at(-1));durs.append(950)
    for j in range(0,len(path),3):
        frames.append(at(j));durs.append(90)
    frames.append(at(len(path)-1));durs.append(1100)
    save_gif("snake.gif",frames,durs,80)


def polygon(d,points,fill,outline=None):
    d.polygon([(round(x),round(y)) for x,y in points],fill=fill)
    if outline:
        p=[(round(x),round(y)) for x,y in points];d.line(p+[p[0]],fill=outline,width=1)


def contribution_3d(s,days,v,*_):
    h=348
    im=panel_base(W,h,grid=True)
    d=ImageDraw.Draw(im)
    text(d,(28,24),"CONTRIBUTION TERRAIN  //  3D",26,TEAL,weight="bold",mono=True)
    text(d,(28,58),"Each raised tile represents an active calendar day; height shows its recorded count.",16,MUTED)
    text(d,(W-28,27),s["captured_date_utc"],16,MUTED,mono=True,anchor="ra")
    offset=(days[0].weekday()+1)%7
    def p(c,r,z=0):
        return (47+c*18.9+r*7.3,219+c*-0.5+r*10.0-z)
    # Calendar plane, every real date. Painter from back (small r) to front.
    for row in range(7):
        for i,dt in enumerate(days):
            c,r=divmod(i+offset,7)
            if r!=row: continue
            n=v.get(dt,0)
            a,b,e,f=p(c,r),p(c+.78,r),p(c+.78,r+.78),p(c,r+.78)
            polygon(d,[a,b,e,f],COLS[level(n)],"#203f50")
    # Stacked active days. Scale is linear and bounded for a more active year.
    # Sorting by isometric front edge keeps sides and tops readable.
    for dt,n in sorted(v.items(),key=lambda kv:(((kv[0]-days[0]).days+offset)%7,-((kv[0]-days[0]).days+offset)//7)):
        c,r=divmod((dt-days[0]).days+offset,7)
        scale=min(6.2,132/max(v.values(),default=1))
        z=n*scale
        a,b,e,f=p(c,r),p(c+.78,r),p(c+.78,r+.78),p(c,r+.78)
        A,B,E,F=p(c,r,z),p(c+.78,r,z),p(c+.78,r+.78,z),p(c,r+.78,z)
        col=COLS[level(n)]
        polygon(d,[b,e,E,B],blend("#183047",col,.45),"#254554")
        polygon(d,[f,e,E,F],blend("#20354d",col,.68),"#2b5563")
        polygon(d,[A,B,E,F],col,blend(col,"#f2ffff",.35))
        if n>=5:
            text(d,((A[0]+B[0]+E[0]+F[0])/4,min(A[1],B[1])-7),str(n),13,TEXT,weight="bold",mono=True,anchor="ms")
    # Calendar month labels are aligned beneath the plane.
    seen=set()
    for i,dt in enumerate(days):
        c,r=divmod(i+offset,7)
        key=(dt.year,dt.month)
        if key not in seen:
            seen.add(key)
            x,y=p(c,7.3)
            text(d,(x-4,y+5),calendar.month_abbr[dt.month],13,MUTED,mono=True,anchor="la")
    text(d,(28,322),f"{s['displayed_total']} contributions  /  {len(v)} active days  •  height: contribution count  •  public snapshot",13,MUTED,mono=True)
    im.save(HERE/"contributions-3d.png",optimize=True)


def skills():
    h=254
    im=panel_base(W,h)
    d=ImageDraw.Draw(im)
    text(d,(27,20),"TECHNOLOGY STACK  //  TRAINING & LABS",23,TEAL,weight="bold",mono=True)
    rows=[
        ("WINDOWS / IDENTITY",["WINDOWS SERVER","ACTIVE DIRECTORY","GROUP POLICY","DNS / DHCP"],BLUE),
        ("LINUX / INFRA",["LINUX","BASH","VMWARE","DOCKER"],TEAL),
        ("NETWORKING / SOC",["TCP/IP + VLAN","WIRESHARK","SPLUNK SIEM","NMAP"],VIOLET),
        ("AUTOMATION",["PYTHON","SQL BASICS","LOG ANALYSIS","DEFENSIVE AI (LEARNING)"],GOLD),
    ]
    for i,(lab,items,col) in enumerate(rows):
        y=60+i*46
        text(d,(28,y+16),lab,16,col,weight="bold",mono=True,anchor="lm")
        x=285
        for item in items:
            x+=pill(d,x,y,item,col,size=14,pad=10,height=32)+9
    im.save(HERE/"skills.png",optimize=True)


def draw_icon(d,x,y,kind,col):
    # small original line icons in a bounded square.
    d.rounded_rectangle((x,y,x+64,y+64),radius=12,fill=blend(PANEL,col,.12),outline=blend(LINE,col,.55),width=2)
    if kind=="server":
        for k in range(3):
            yy=y+13+k*14
            d.rounded_rectangle((x+11,yy,x+53,yy+10),radius=3,outline=col,width=2)
            d.ellipse((x+43,yy+3,x+47,yy+7),fill=col)
    elif kind=="health":
        d.line([(x+10,y+38),(x+20,y+38),(x+26,y+19),(x+35,y+46),(x+42,y+30),(x+54,y+30)],fill=col,width=3)
    elif kind=="logs":
        for k,l in enumerate((40,33,26)):
            yy=y+16+k*15;d.ellipse((x+10,yy,x+15,yy+5),fill=col)
            d.line((x+22,yy+2,x+22+l-12,yy+2),fill=col,width=2)
    elif kind=="flag":
        d.line((x+20,y+12,x+20,y+52),fill=col,width=3)
        d.polygon([(x+21,y+13),(x+50,y+23),(x+21,y+34)],outline=col,fill=blend(PANEL,col,.2),width=2)


def card(name,title,subtitle,desc,tag,kind,color):
    w,h=540,178
    im=panel_base(w,h)
    d=ImageDraw.Draw(im)
    draw_icon(d,19,20,kind,color)
    text(d,(97,22),title,24,TEXT,weight="bold")
    text(d,(97,54),subtitle,16,color,weight="bold",mono=True)
    text(d,(19,99),desc,16,MUTED)
    pill(d,19,133,tag,color,size=14,pad=11,height=29)
    text(d,(w-19,149),"VIEW PROJECT  →",13,color,weight="bold",mono=True,anchor="rm")
    im.save(HERE/name,optimize=True)


def main():
    s,days,v,current,longest=read_snapshot()
    hero(); typing(); divider(); stats(s,days,v,current,longest)
    snake(s,days,v); contribution_3d(s,days,v); skills()
    card("project-infrastructure.png","Infrastructure Labs","WINDOWS / AD / LINUX / NETWORK","Read-only audits, runbooks, safe sample data","29 TESTS PASSED","server",TEAL)
    card("project-linux-health.png","Linux Health Audit","RESOURCE MONITORING","Load, memory and filesystem review","12 TESTS PASSED","health",BLUE)
    card("project-auth-triage.png","Authentication Triage","SOC / LOG ANALYSIS","Offline Windows and Linux auth-event review","16 TESTS PASSED","logs",VIOLET)
    card("project-ctf.png","CTF Generator","EDUCATIONAL FORK","Upstream credited • setup improvements","3 TESTS PASSED","flag",GOLD)
    print("Public contribution snapshot:",s["displayed_total"],"active days:",len(v),"current streak:",current,"longest:",longest)
    for f in sorted(HERE.glob("*")):
        if f.suffix in (".gif",".png"):
            with Image.open(f) as im:
                print(f.name,im.size,getattr(im,"n_frames",1),f.stat().st_size)
    
if __name__=="__main__":
    main()
