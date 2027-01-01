"""A puppy postmaster, with a jointed head and a swinging envelope."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from world_scene import *
s.cycles.samples=20
navy='224784'
teal='129293'
gold='ffbd25'
g=group()
for z,c in [(-1.52,navy),(-1.42,gold),(-1.34,teal)]:
    ball(g,c,0,0,z,2.52,1.52,.2)
for d in [-1,1]:
    ball(g,'ffaf57',d*.48,-.42,-1.03,.37,.49,.211)
    flower(g,d*1.92,-.4,-1.04,.194)
box(g,red,1.62,.25,-.39,.87,.92,1.72,.32)
box(g,navy,1.62,-.222,-.18,.62,.07,.15,.034)
box(g,iv,1.62,-.229,-.58,.39,.057,.24,.02)
for i in range(3):
    box(g,['e48233','ff6865','feb533'][i],-1.58,.16,-1.01+i*.341,1.07-i*.19,.82,.389,.071)
    box(g,iv,-1.58,.16,-1.01+i*.341,.159,.848,.4,.05)
body=group(g)
ball(body,navy,0,0,-.43,.83,.62,.81)
head=group(body,z=.59)
puppy=animal(6,head)
hat=group(head,-.067,.08,.74,rot=(0,-.11,0))
ball(hat,navy,0,-.5,-.041,.723,.495,.097)
ball(hat,teal,0,0,.045,.86,.745,.33)
ball(hat,gold,0,-.738,.126,.149,.053,.152)
letter=group(body,0,-.93,-.533)
box(letter,iv,0,0,0,1.52,.169,.91,.082)
for d in [-1,1]:
    ball(letter,'ffaf57',d*.745,-.022,.03,.215,.24,.31,d*.46)
    box(letter,'ee9968',d*.32,-.091,.217,.77,.049,.05,.02,-.54*d)
    ball(letter,red,d*.07,-.132,.025,.101,.049,.157,d*.63)
for i in range(9):
    t=(i-4)/4
    head.rotation_euler.z=.4*t
    head.rotation_euler.y=.125*t
    head.rotation_euler.x=.08*abs(t)
    letter.rotation_euler.y=-.14*t
    letter.location.z=-.533+.16*t*t
    body.location.x=t*.091
    render('p'+str(i),540,360,5.72)
