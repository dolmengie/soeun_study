"""Render original toy miniatures with Blender 4.3. Pass 'hero', 'poster' or 'toys' after --."""
import bpy as b, math, sys, os
from mathutils import Vector
from math import sin, cos, pi
mode=sys.argv[-1]
out=os.environ.get('GARDEN_OUT','/tmp/garden')
os.makedirs(out,exist_ok=True)
s=b.context.scene
b.ops.object.select_all(action='SELECT')
b.ops.object.delete(use_global=False)
s.render.engine='CYCLES'
s.cycles.samples=28
s.cycles.use_denoising=False
s.render.film_transparent=True
s.view_settings.view_transform='Standard'
s.view_settings.exposure=-.55
s.world.use_nodes=True
s.world.node_tree.nodes.get("Background").inputs[0].default_value=(.86,.91,1,1)
s.world.node_tree.nodes.get("Background").inputs[1].default_value=.55
b.ops.object.camera_add(location=(0,-14,3.6))
cam=b.context.object
cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
s.camera=cam
def light(x,y,z,p,size,color):
    b.ops.object.light_add(type='AREA',location=(x,y,z))
    ob=b.context.object
    ob.data.energy=p
    ob.data.color=color
    ob.data.shape='DISK'
    ob.data.size=size
    ob.rotation_euler=(-ob.location).to_track_quat('-Z','Y').to_euler()
light(-4,-5,7,730,5,(1,.91,.8))
light(4,-3,3,270,4,(.92,.96,1))
light(2,3,5,800,3,(1,.87,.67))
iv='fff6e5'; yellow='ffbc18'; red='ee4339'; blush='ff8287'; pink='ff5584'
leaf='56bb56'; mint='15bb9d'; blue='458ef4'; brown='994825'; orange='ff781d'; ink='321c32'; white='ffffff'; lilac='a777ee'
mats={}
def put(o,p,pos,col=None,rot=(0,0,0)):
    o.parent=p
    o.location=pos
    o.rotation_euler=rot
    if col:
        if col not in mats:
            m=b.data.materials.new(col)
            m.use_nodes=True
            bs=m.node_tree.nodes.get('Principled BSDF')
            bs.inputs['Base Color'].default_value=tuple((v/255)**2.2 for v in bytes.fromhex(col))+(1,)
            bs.inputs['Roughness'].default_value=.22 if col==ink else .46
            mats[col]=m
        o.data.materials.append(mats[col])
        for f in o.data.polygons:f.use_smooth=True
    return o
def group(p=None,x=0,y=0,z=0,rot=(0,0,0)):
    o=b.data.objects.new('joint',None)
    s.collection.objects.link(o)
    return put(o,p,(x,y,z),rot=rot)
def ball(p,c,x,y,z,a,r=None,h=None,t=0):
    b.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=24)
    o=put(b.context.object,p,(x,y,z),c,(0,t,0))
    o.scale=(a,r or a,h or a)
    return o
def box(p,c,x,y,z,a,r,h,k=.12,t=0):
    b.ops.mesh.primitive_cube_add(size=1)
    o=put(b.context.object,p,(x,y,z),c,(0,t,0))
    o.dimensions=(a,r,h)
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bevel=o.modifiers.new('soft','BEVEL')
    bevel.width=k
    bevel.segments=6
    o.modifiers.new('weighted','WEIGHTED_NORMAL')
    return o
def ring(p,c,x,y,z,a,r,rot=(0,0,0)):
    b.ops.mesh.primitive_torus_add(major_radius=a,minor_radius=r,major_segments=56,minor_segments=16)
    return put(b.context.object,p,(x,y,z),c,rot)
def face(p,y,z,w):
    eyes=[]
    for d in [-1,1]:
        e=group(p,d*.36*w,y,z)
        ball(e,ink,0,0,0,.087*w,.065*w,.116*w)
        ball(e,white,-.023*w,-.057*w,.049*w,.028*w)
        eyes.append(e)
        ball(p,blush,d*.55*w,y+.053*w,z-.133*w,.119*w,.047*w,.072*w)
    return eyes
def mouth(p,y,z,w):
    for i in range(13):
        a=(i-6)*.17
        ball(p,ink,.14*w*sin(a),y,z-.13*w*cos(a),.024*w)
def flower(p,x,y,z,w,c=yellow):
    for i in range(5):
        a=i*pi*.4
        ball(p,c,x+w*.63*sin(a),y,z+w*.63*cos(a),.42*w,.32*w,.49*w,a)
    ball(p,white,x,y-.21*w,z,.42*w)
def bunny(p):
    body=group(p,0,0,-.63)
    ball(body,mint,0,0,0,.66,.56,.67)
    ball(body,iv,0,0,.34,.59,.5,.45)
    box(body,mint,0,-.424,.06,.76,.25,.48,.12)
    for d in [-1,1]:
        box(body,mint,d*.34,-.43,.28,.14,.13,.46,.055,d*.2)
        ball(body,yellow,d*.3,-.565,.18,.077)
        ball(body,iv,d*.36,-.2,-.52,.29,.42,.22,-d*.16)
    ball(body,'adeed7',0,-.55,-.047,.21,.052,.145)
    arm=group(body,.53,0,.25)
    ball(arm,iv,.29,-.13,0,.46,.206,.19)
    ball(body,iv,-.61,-.12,.06,.209,.23,.366,.54)
    head=group(body,0,-.05,1)
    ears=[]
    for d in [-1,1]:
        ear=group(head,d*.405,0,.49)
        ball(ear,iv,0,0,.52,.275,.229,.684)
        ball(ear,'ff9e9e',0,-.173,.55,.156,.075,.498)
        ears.append(ear)
    ball(head,iv,0,0,0,1,.78,.85)
    ball(head,iv,0,-.055,-.16,1.016,.756,.693)
    eyes=face(head,-.749,.044,1.05)
    ball(head,'a94a49',0,-.815,-.02,.074,.051,.048)
    mouth(head,-.809,-.044,.95)
    flower(head,-.684,-.39,.64,.227,'ffad0d')
    return head,ears,eyes,arm
def chick(p):
    ball(p,yellow,0,0,0,.55,.49,.56)
    for d in [-1,1]:
        ball(p,orange,d*.19,-.122,-.48,.155,.199,.086)
        ball(p,yellow,d*.51,-.03,-.083,.145,.184,.25,-d*.83)
        ball(p,'ffae13',d*.047,0,.55,.074,.073,.153,d*.52)
    face(p,-.456,.072,.55)
    ball(p,orange,0,-.501,.006,.132,.105,.07)
def render(name,width,height,span):
    cam.data.ortho_scale=span
    s.render.resolution_x=width
    s.render.resolution_y=height
    s.render.resolution_percentage=100
    s.render.filepath=os.path.join(out,name+'.png')
    b.ops.render.render(write_still=True)
if __name__!='__main__':
    pass
elif mode=='road':
    for name,c in [('driver',red),('traffic',blue),('taxi',yellow)]:
        g=group()
        for d in (-1,1):
            for side in (-1,1):
                box(g,'343254',side*.673,0,d*.711,.27,.43,.54,.114)
            box(g,iv,d*.382,-.04,1.043,.305,.3,.22,.107)
        box(g,c,0,0,0,1.415,.56,2.32,.273)
        box(g,'344661',0,-.212,-.06,1.257,.456,1.449,.21)
        box(g,'85dcf7',0,-.412,.388,1.047,.188,.46,.09)
        box(g,c,0,-.539,-.179,1.068,.291,.838,.137)
        for d in (-1,1):
            box(g,iv,d*.38,-.271,.901,.292,.132,.187,.065)
            box(g,'ffa546',d*.45,-.25,-.895,.26,.15,.164,.067)
            ball(g,c,d*.732,-.25,.16,.116,.09,.085)
        render(name,154,212,1.87)
        for ob in list(g.children_recursive)+[g]:b.data.objects.remove(ob,do_unlink=True)
elif mode!='toys':
    hare=group(None,-.395,0,-.379)
    head,ears,eyes,arm=bunny(hare)
    bird=group(None,1.15,-.66,-1.03)
    chick(bird)
    bird.rotation_euler.z=-.24
    for frame in range(32 if mode=='hero' else 1):
        t=frame*2*pi/32
        head.rotation_euler.y=-.126+.096*sin(t)
        head.rotation_euler.z=-.125+.11*sin(t)
        ears[0].rotation_euler.y=-.247+.077*sin(t-.9)
        ears[1].rotation_euler.y=.239+.127*sin(t-.75)
        for eye in eyes:eye.scale.z=.08 if frame==18 else (.57 if frame in (17,19) else 1)
        arm.rotation_euler.y=-.536-.401*sin(3*t)
        arm.rotation_euler.x=.29
        hare.scale.z=1+.024*sin(t*2)
        u=max(0,min(1,(frame-7)/16))
        bird.location.z=-.98+1.47*u*(1-u)
        bird.scale.z=1-.1*max(0,cos(4*t))**7
        bird.rotation_euler.y=-.12*sin(t*2)
        render('%03d'%frame,550,450,4.62)
else:
    def label(p,x,y,z,ch,w,c):
        b.ops.object.text_add()
        obj=put(b.context.object,p,(x,y,z),rot=(pi/2,0,0))
        obj.data.body=ch
        obj.data.align_x=obj.data.align_y='CENTER'
        obj.data.size=w
        obj.data.extrude=.034
        obj.data.bevel_depth=.017
        obj.data.materials.append(mats[c])
    def apple(p,x,y,z,w):
        for d in [-1,1]:ball(p,red,x+d*.29*w,y,z,.668*w,.79*w,.86*w,d*.18)
        ball(p,brown,x,y,z+w*.91,.09*w,.09*w,.31*w)
        ball(p,leaf,x+.28*w,y,z+1*w,.18*w,.13*w,.37*w,1.21)
    def pencil(p,x,z,t,c):
        a=group(p,x,-.52,z,(0,t,0))
        box(a,c,0,0,.01,.31,.31,1.61,.1)
        box(a,iv,0,0,.66,.34,.34,.17,.064)
        box(a,blush,0,0,.85,.32,.32,.29,.096)
        b.ops.mesh.primitive_cone_add(vertices=48,radius1=0,radius2=.197,depth=.43)
        put(b.context.object,a,(0,0,-.99),'ffc58a')
        ball(a,ink,0,0,-1.16,.053,.053,.09)
    for name in 'writing drawing rabbit spot number cooking memory poop brush tree animals car'.split():
        g=group(None,rot=(0,0,-.16))
        size=3.9
        if name=='writing':
            box(g,blue,-.27,0,0,1.77,1.35,1.78,.23)
            box(g,iv,-.27,-.672,0,1.45,.13,1.46,.065)
            label(g,-.27,-.778,0,'A',1.53,blue)
            pencil(g,.78,.09,.41,yellow)
        if name=='drawing':
            ball(g,'ffd299',0,0,0,1.42,.29,1.05,-.23)
            for i,c in enumerate([red,yellow,leaf,blue,lilac]):
                t=i*.82-1.72
                ball(g,c,sin(t)*1.01,-.219,.717*cos(t)+.18*sin(t),.196,.13,.186)
            ball(g,brown,-.42,-.291,-.395,.25,.074,.18)
            pencil(g,.37,.09,.72,pink)
        if name=='rabbit':
            head,ears,eyes,arm=bunny(g)
            g.location.z=-.18
            arm.rotation_euler.y=-.5
            head.rotation_euler.y=-.19
            for i in (0,1):ears[i].rotation_euler.y=i*.57-.32
            size=5.36
        if name=='spot':
            lens=group(g,-.28,0,.33,(0,-.77,0))
            box(lens,orange,0,0,-1.22,.4,.4,1.32,.16)
            box(lens,yellow,0,0,-.96,.46,.46,.25,.086)
            ball(lens,'98eaff',0,0,0,.82,.17,.82)
            ring(lens,blue,0,0,0,.84,.146,(pi/2,0,0))
            flower(g,-.25,-.19,.36,.42,pink)
            size=4.4
        if name=='number':
            for i,c in enumerate([red,blue,yellow]):
                x=[-.61,.61,0][i]
                z=[-.52,-.52,.658][i]
                box(g,c,x,0,z,1.14,1.13,1.14,.17)
                ball(g,white,x,-.59,z,.01)
                label(g,x,-.61,z,str(i+1),1.015,white)
            size=4.52
        if name=='cooking':
            box(g,red,0,0,-.35,2.05,1.58,1.35,.45)
            box(g,iv,0,0,.214,2.18,1.675,.18,.09)
            ball(g,red,0,0,.34,1.065,.85,.316)
            box(g,yellow,0,0,.703,.6,.39,.285,.123)
            for d in [-1,1]:box(g,yellow,d*1.18,0,-.056,.638,.45,.28,.13)
            face(g,-.79,-.261,.82)
            mouth(g,-.807,-.303,.85)
        if name=='memory':
            for d,c in [(-1,lilac),(1,pink)]:
                a=group(g,.555*d,-d*.26,0,(0,d*.29,0))
                box(a,c,0,0,0,1.49,.26,1.99,.128)
                box(a,iv,0,-.137,0,1.259,.109,1.736,.055)
                flower(a,0,-.201,0,.48,yellow)
            size=4.3
        if name=='poop':
            for j in range(3):
                ball(g,'c86a34',.075*(j%2),0,j*.529-.63,1.22-.257*j,.78-.146*j,.536)
            ball(g,'c86a34',-.089,0,.785,.31,.29,.41,-.49)
            face(g,-.651,-.095,.88)
            mouth(g,-.695,-.16,.86)
        if name=='brush':
            for d in [-1,1]:
                ball(g,iv,d*.342-.15,0,.36,.623,.609,.69)
                ball(g,iv,d*.353-.15,0,-.281,.355,.359,.76,-d*.133)
            face(g,-.587,.35,1)
            mouth(g,-.611,.225,.85)
            a=group(g,.858,-.518,0,(0,.344,0))
            box(a,mint,0,0,0,.24,.225,2.11,.11)
            for i in range(4):box(a,blue,-.183,0,.426+i*.147,.35,.21,.124,.05)
        if name=='tree':
            ball(g,'87cc39',0,0,-1.027,1.288,.943,.229)
            box(g,brown,0,0,-.436,.46,.47,1.38,.209)
            for d in [-1,1]:ball(g,leaf,d*.505,0,.32,.675,.62,.628)
            ball(g,leaf,0,0,.67,.709,.72,.695)
            for x,z in ((-.623,.321),(.056,.841),(.548,.149)):apple(g,x,-.652,z,.207)
            flower(g,-.724,-.42,-.831,.207)
            size=4.47
        if name=='animals':
            for d in [-1,1]:
                ball(g,'c9793a',d*.87,0,.733,.391,.236,.422)
                ball(g,blush,d*.87,-.208,.74,.21,.064,.222)
            ball(g,'e2934a',0,0,0,1.144,.812,1.028)
            face(g,-.768,.143,1.16)
            ball(g,'ffdda9',0,-.77,-.197,.468,.178,.35)
            ball(g,ink,0,-.927,-.085,.156,.097,.107)
            mouth(g,-.947,-.173,1.23)
            apple(g,.889,-.855,-.55,.438)
            size=4.48
        if name=='car':
            g.rotation_euler.z=-.53
            box(g,red,0,0,-.281,2.968,1.54,.96,.36)
            box(g,yellow,-.19,0,.188,1.975,1.432,1.39,.37)
            for d in [-1,1]:
                box(g,'73ceff',d*.407-.19,-.701,.451,.684,.135,.6,.066)
                ball(g,iv,1.432,d*.444,-.209,.117,.2,.18)
                for k in [-1,1]:
                    ball(g,'393456',d*.873,k*.72,-.684,.437,.245,.437)
                    ball(g,iv,d*.873,k*.94,-.684,.21,.075,.21)
            box(g,'73ceff',.791,0,.51,.123,1.06,.538,.062)
            size=4.72
        yaw=g.rotation_euler.z
        for frame in range(16):
            t=frame*2*pi/16
            g.rotation_euler.z=yaw+.55*sin(t)
            g.rotation_euler.y=.095*sin(t*2)
            g.location.z+=.085*sin(t*2)
            render(name+"%03d"%frame,320,210,size*1.05)
            g.location.z-=.085*sin(t*2)
        for ob in list(g.children_recursive)+[g]:b.data.objects.remove(ob,do_unlink=True)
