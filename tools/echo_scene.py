"""GARDEN_OUT=/tmp/echo blender -b -P tools/echo_scene.py -- echo"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from world_scene import *
s.cycles.samples=22
navy='24396b'
gold='ffbb34'
coral='ff6256'
aqua='19c4ce'
g=group()
for c,z,width in [('533d9b',-1.52,2.74),(gold,-1.41,2.71),('875acc',-1.31,2.66)]:
    ball(g,c,0,.2,z,width,1.92,.21)
for d in [-1,1]:
    ball(g,orange,d*.45,-.33,-1.04,.37,.52,.18)
    for k in range(3):
        x=d*(1.83+.24*k)
        ball(g,gold,x,.63,-.22,.104,.104,.65-.17*k)
        ball(g,iv,x,.63,.42-.17*k,.14)
body=group(g)
ball(body,navy,0,0,-.38,.85,.67,.85)
ball(body,iv,0,-.34,-.39,.693,.47,.79)
head=group(body,z=.76)
h=animal(5,head)
for d in [-1,1]:
    ball(body,coral,d*.187,-.846,-.119,.203,.102,.152,d*.23)
ball(body,gold,0,-.955,-.118,.109)
hat=group(head,-.22,.01,.826,rot=(0,-.22,0))
ring(hat,gold,0,0,0,.483,.065)
ball(hat,coral,0,0,.078,.53,.52,.235)
ball(hat,gold,0,0,.325,.106)
eyes=[e for e in h.children if e.type=='EMPTY' and abs(e.location.y+.776)<.005]
arms=[]
for d,c in [(-1,coral),(1,aqua)]:
    arm=group(body,d*.71,-.17,-.23)
    arms.append(arm)
    ball(arm,navy,d*.22,-.32,0,.281,.25,.57,d*1.17)
    ball(arm,'dc9451',d*.51,-.68,.32,.069,.072,.53,d*.37)
    ball(arm,gold,d*.69,-.68,.79,.205)
    drum=group(g,d*1.13,-1.04,-.769)
    box(drum,c,0,0,0,1.37,1.07,.896,.294)
    for z in [-.31,.32]:
        box(drum,gold,0,0,z,1.42,1.115,.13,.061)
    box(drum,iv,0,0,.414,1.37,1.081,.184,.088)
    for x in [-.48,0,.48]:
        box(drum,iv,x,-.544,0,.203,.081,.204,.04,pi/4)
for side in [0,-1,1,2]:
    for f in (range(5) if side else [0]):
        t=sin(f*pi/8)
        lean=t*side if abs(side)==1 else 0
        head.rotation_euler.y=.19*lean
        head.rotation_euler.z=.32*lean
        head.rotation_euler.x=.18*t
        body.location.z=-.096*t
        for eye in eyes:eye.scale.z=1-.91*t if side==2 else 1
        for i,d in enumerate([-1,1]):
            swing=t if side==d else -.16*t if side!=2 else .58*t
            arms[i].rotation_euler.x=.54*swing
            arms[i].rotation_euler.y=d*.08*swing
        render(('still' if not side else {1:'b',-1:'a',2:'z'}[side]+str(f)),540,360,5.66)
