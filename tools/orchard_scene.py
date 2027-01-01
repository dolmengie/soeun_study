"""Blender -> transparent action frames and fruit stand, see render-orchard.sh."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.realpath(__file__)))
from world_scene import *
s.cycles.samples=21
if mode=='stall':
    g=group()
    for i in range(11):
        x=(i-5)*.91
        c='ff6861' if i%2==0 else 'fff2cb'
        a=group(g,x,0,.22,rot=(.32,0,0))
        box(a,c,0,0,0,.927,1.59,.236,.102)
        box(g,c,x,-.758,-.105,.924,.231,.613,.108)
        ball(g,c,x,-.756,-.321,.461,.118,.298)
    render('awning',1320,203,10)
    clean(g)
    g=group()
    box(g,'964c25',0,0,-.49,4.7,1.44,.56,.154)
    for i in range(9):
        x=(i-4)*.506
        box(g,['ee9b4b','ffb861','f8a757'][i%3],x,-.312,-.395,.48,1.096,.983,.103)
    for x in [-2.1,2.1]:
        box(g,'cd6f33',x,-.915,-.39,.363,.232,1.035,.07)
        for z in [-.69,-.18]:ball(g,'ffe082',x,-1.042,z,.058)
    box(g,'ffbe71',0,-.958,.095,4.919,.324,.258,.107)
    box(g,'ffd49b',0,-.953,-.89,4.933,.331,.234,.094)
    render('crate',522,250,5.24)
    clean(g)
    g=group()
    for d in [-1,1]:
        t=group(g,3.98*d,0,-1.9)
        ball(t,'8f522d',0,0,1.14,.26,.252,1.46)
        for x,z in [(-.62,2.17),(.62,2.17),(0,2.85)]:ball(t,'369c63',x,0,z,1.02)
        for x,z in [(-.78,2.13),(.75,1.96),(.04,2.78)]:
            f=group(t,x,-1,z);f.scale=(.325,)*3;fruit(f,'apple')
        cloud(g,2.19*d,.66,1.14,.98)
        ball(g,'87d774',3*d,.8,-2.31,3.7,1,1.87)
    for i in range(13):
        box(g,'fff3c9',i*.803-4.815,-.18,-1.028,.44,.222,1.224,.105)
    box(g,'f3b574',0,-.31,-.905,10,.18,.227,.083)
    ball(g,'b4da65',0,-1,-2.314,8,2,1.19)
    render('orchard',1440,644,10)
else:
    g=group(z=-.048)
    bear=mode=='bear'
    coat='3ca5c2' if bear else 'f86a57'
    fur='c98849' if bear else 'fff7ed'
    ball(g,coat,0,0,-1.036,.817,.63,.882)
    box(g,'ffdc78',0,-.528,-1.028,1.04,.26,.95,.18)
    arms=[]
    for d in [-1,1]:
        box(g,'ffdb63',d*.36,-.527,-.785,.2,.22,.772,.082,-d*.18)
        ball(g,iv,d*.333,-.664,-.739,.078)
        arm=group(g,d*.636,-.13,-.797)
        arms.append(arm)
        ball(arm,coat,d*.21,-.194,-.172,.32,.338,.298)
        ball(arm,fur,d*.382,-.36,-.37,.271,.265,.319)
    h=group(g,0,-.085,.281 if not bear else .382)
    head=animal(8 if bear else 0,h)
    eyes=[o for o in head.children if o.type=='EMPTY' and abs(o.location.y+.776)<.005]
    if bear:
        box(h,'5bacf4',0,-.092,.789,1.537,1.002,.476,.216)
        ball(h,'297dbb',0,-.647,.61,.886,.636,.102)
        ball(h,'ffce43',0,0,1.057,.152)
    for i in range(22):
        t=i/21
        beat=sin(t*pi)**2
        h.rotation_euler=(.074*beat,sin(t*pi*2)*.117,(-1 if bear else 1)*(.086+.239*beat))
        g.location.z=-.109+.219*sin(t*pi*2)**2
        for j,arm in enumerate(arms):
            arm.rotation_euler.y=(1 if j==0 else -1)*beat*(1.414+.36*sin(t*pi*6))
        for eye in eyes:eye.scale.z=1-.92*math.exp(-((i-6)/.92)**2)
        render(mode+'%02d'%i,304,320,3.622)
