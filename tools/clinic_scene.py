"""Blender 4.3. See render-clinic.sh. Align the eyes and face using one camera."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from studio_scene import *
s.cycles.samples=20
g=group(rot=(-.19,0,-.09))
# Rounded handle with a little flower and a rubber thumb pad.
box(g,'21aeaa',.24,0,-.075,2.67,.4,.39,.188)
box(g,'66ede1',.68,-.134,-.052,1.59,.241,.331,.118)
box(g,'fff9ee',-.68,0,-.054,1.17,.324,.226,.1)
box(g,'ff7091',-1.052,0,-.067,.999,.432,.252,.12)
for i in range(6):
    for j in range(3):
        box(g,white if j!=0 or i%3==1 else 'a0f5ff',-1.433+i*.15,(j-1)*.125,.23,.14,.122,.389+.045*abs(2.5-i),.05)
flower(g,1.11,-.26,-.06,.16,white)
for i in range(4):
    box(g,'0fa2a1',.12+i*.154,-.251,-.064,.058,.05,.197,.024,.13)
render('wand',436,204,3.41)
for i in range(10):
    r=.1+.053*cos(i*3.3)
    ball(g,('74e0ff','f3fcff','a5f4ff')[i%3],-1.46+.098*i,-.14,.46+.13*sin(i*.383),r)
render('suds',436,204,3.41)
clean(g)
g=group(rot=(.07,.1,-.08))
box(g,'ffae3b',0,0,-.05,1.49,1.26,1.69,.47)
ring(g,'ff8e27',.76,.02,-.016,.449,.123,(pi/2,0,0))
box(g,'ffdc72',0,0,.721,1.53,1.36,.31,.153)
box(g,'3ccbf2',0,0,.846,1.33,1.113,.093,.043)
face(g,-.64,.11,.92)
mouth(g,-.646,.01,1.24)
render('mug',275,275,2.91)
clean(g)
g=group(rot=(0,-.16,.1))
box(g,'10b5ae',0,0,.15,1.267,.701,1.84,.28)
box(g,'fff2c1',0,0,1.059,1.277,.362,.16,.072)
box(g,'ffbb5c',0,0,-.919,.815,.626,.465,.138)
box(g,white,0,-.23,.185,.947,.421,1.014,.204)
face(g,-.453,.26,.671)
mouth(g,-.454,.137,1.03)
render('mint',260,300,2.65)
clean(g)
for i in [0,7,18,19,8,3,15,13]:
    g=group(z=-.19,rot=(-.135,0,0))
    h=animal(i,g)
    eyes=[child for child in h.children if child.type=='EMPTY' and abs(child.location.y+.776)<.005]
    assert len(eyes)==2
    for child in list(h.children):
        x,y,z=child.location
        if y<-.69 and z<-.105 and abs(x)<.55:
            b.data.objects.remove(child,do_unlink=True)
    ball(h,fur[i],0,-.26,-.532,1.169,.778,.797)
    for d in [-1,1]:ball(h,blush,d*.79,-.847,-.23,.14,.049,.076)
    box(h,'eb7584',0,-.913,-.689,1.869,.373,1.035,.183)
    box(h,'752944',0,-1.057,-.699,1.747,.212,.898,.103)
    ball(h,'fa7184',0,-1.169,-1.047,.623,.074,.111)
    for obj in g.children_recursive:obj.hide_render=obj.parent in eyes
    render('face%d'%i,610,664,3.262)
    if i==0:
        for obj in g.children_recursive:obj.hide_render=obj.parent not in eyes
        render('eyes',610,664,3.262)
    clean(g)
