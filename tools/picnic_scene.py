"""A quilt on a woodland clearing, shot overhead in two compositions."""
import os, sys, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from world_scene import *
s.cycles.samples=18
cam.location=(0,0,16)
cam.rotation_euler=(0,0,0)
for name,w,h in [('tall',768,1152),('wide',1248,624)]:
    rng=random.Random(78)
    g=group()
    a,bh=6*w/max(w,h),6*h/max(w,h)
    box(g,'a9db61',0,0,-.34,2*a+3,2*bh+3,.5)
    # Soft lawn and clover on either side of the blanket.
    for i in range(74):
        x,y=rng.uniform(-a,a),rng.uniform(-bh,bh)
        if abs(x)<a*.73 and abs(y)<bh*.81:continue
        d=rng.uniform(.08,.28)
        ball(g,rng.choice(['91cd57','c6ea78','9ed75b']),x,y,-.10,d,d*.65,.016)
    mat=group(g,y=-.19,rot=(0,0,.027))
    mw,mh=1.77*a,1.68*bh
    box(mat,'bb6244',0,0,-.015,mw+.09,mh+.09,.15,.074)
    box(mat,'fff0be',0,0,.056,mw,mh,.13,.064)
    for j in range(2):
        width,length=(mw,mh) if not j else (mh,mw)
        stripe=group(mat,rot=(0,0,j*pi/2))
        for d in [-1,1]:
            for inset,thick in [(.11,.12),(.24,.04)]:
                box(stripe,'ef8160',d*(width*.5-inset),0,.127,thick,length-.065,.01,.004)
        for i in range(int(width/.45)):
            x=-width/2+(i+.5)*.45
            box(stripe,'ffdea6',x,0,.122+j*.003,.217,length-.57,.004,.001)
            for d in [-1,1]:
                box(stripe,iv,x,d*(length/2+.057),-.01,.115,.25,.068,.032)
    for side in [-1,1]:
        for i in range(14):
            t=i/13
            x=side*(a+.11+.22*sin(14*t))
            y=bh*(2*t-1)
            ball(g,rng.choice(['3db579','71bd4e','549f43']),x,y,.1,.48,.64,.47)
            for j in range(3):
                ball(g,rng.choice(['72d15e','a6dc44','46ae58']),x+side*(j-1)*.19,y+.09*j,.43,.14,.29,.15,.3)
            if i%2==0:
                f=group(g,x-side*.33,y,.61,rot=(-pi/2,0,0))
                flower(f,0,0,0,.209,rng.choice([white,'ff925b','ff7786','ffe651']))
        for i in range(6):
            x=side*(a-.12-i*.57)
            ball(g,'56b86b',x,bh+.11,.18,.56,.57,.48)
            ball(g,'91d653',x-.09,bh-.12,.35,.37,.34,.39)
    # Thermos, cup and a basket of apples.
    basket=group(g,a*.67,bh-.39,.27,rot=(0,0,-.17))
    box(basket,'be783f',0,0,0,1.35,.85,.36,.165)
    for j in range(9):
        box(basket,'f3ae52',.146*(j-4),0,.045,.088,.874,.32,.04)
    for j in range(3):
        apple=group(basket,(j-1)*.39,(-1)**j*.079,.24)
        ball(apple,red if j!=1 else yellow,0,0,0,.229)
        ball(apple,leaf,.069,.082,.21,.081,.132,.042,.29)
        ball(apple,brown,0,0,.244,.028,.028,.066)
    for x,c,r in [(-.72,'149895',.37),(-.52,'fb8455',.24)]:
        ball(g,iv,x*a,bh-.51,.3,r+.04,r+.04,.23)
        ball(g,c,x*a,bh-.51,.39,r,r,.23)
        ring(g,white,x*a,bh-.51,.582,.48*r,.028)
    render(name,w,h,12)
    clean(g)
