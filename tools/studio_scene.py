"""Art for the four toy studios. Run tools/render-studios.sh with Blender 4.3."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from world_scene import *
s.cycles.samples=15
fur=['fff7ed','ae6138','89b3e3','fffefa','ffba31','303951','ffaf57','ffad5b','c98849','fffefa','fff4d4','7ece61','b65b37','ffc64a','f6f6fe','bb8de1','62c9a1','d29455','fff4db','80d682']
colors=['ff6940','23bcad','ffb528','9374fb','fa7589']
if mode in ('guests','look'):
    for i in range(18 if mode=='look' else 20):
        chef=i==18
        visitor=i==19
        kind=8 if chef else 0 if visitor else i
        c=fur[kind]
        g=group(z=-.196)
        body=group(g)
        coat=white if chef else '51adeb' if visitor else c
        ball(body,coat,0,0,-.72,.675,.59,.68)
        ball(body,'fff6c4',0,-.359,-.74,.482,.268,.478)
        if not (visitor or chef):
            ball(g,'669349',0,0,-1.394,1.45,1.05,.211)
            ball(g,'abe455',0,0,-1.31,1.46,1.043,.191)
            flower(g,1.025,-.38,-1.13,.205,[white,yellow,pink][i%3])
            ball(g,'6ab844',-1.018,-.11,-1.075,.099,.089,.228,-.46)
        arms=[]
        for d in [-1,1]:
            ball(g,c,d*.41,-.408,-1.136,.308,.362,.279,d*.3)
            ball(g,'ffdba8',d*.41,-.704,-1.127,.175,.083,.164,d*.3)
            arm=group(body,d*.56,0,-.47)
            arms.append(arm)
            ball(arm,coat,d*.051,-.235,-.164,.216,.237,.33,d*.37)
            ball(arm,c,d*.118,-.381,-.343,.205)
        if chef:
            spoon=group(arms[1],.215,-.41,-.289,rot=(0,.15,0))
            ball(spoon,'b0713f',0,0,.355,.066,.066,.733)
            ball(spoon,'d19254',0,0,1.04,.222,.115,.326)
        ball(body,colors[i%5],0,-.064,-.32,.656,.666,.246)
        ball(body,yellow,0,-.641,-.463,.143)
        joint=group(body,z=.529)
        h=animal(kind,joint)
        if chef:
            box(h,white,0,0,.964,1.315,.983,.462,.137)
            for j in [-1,0,1]:ball(h,white,j*.446,.05,1.279-abs(j)*.095,.412,.457,.373)
            g.location.z=-.228
            g.location.x=-.113
        eyes=[e for e in h.children if e.type=='EMPTY' and abs(e.location.y+.776)<.005]
        if mode=='look':
            # The near paw reaches forward as the eyes follow the food.
            for side in [-1,1]:
                joint.rotation_euler.z=.48*side
                joint.rotation_euler.y=.11*side
                joint.rotation_euler.x=.16
                body.location.x=.065*side
                body.location.z=.073
                for k,arm in enumerate(arms):
                    arm.rotation_euler.x=.98 if k==(side+1)//2 else .28
                    arm.rotation_euler.y=-.67*side if k==(side+1)//2 else 0
                render(('left' if side<0 else 'right')+'%02d'%i,216,216,3.76)
            clean(g)
            continue
        for f in range(17 if chef or visitor else 2):
            wave=sin(pi*f/16)**2 if i>=18 else float(f)
            joint.rotation_euler.y=(.34 if chef else -.232)*wave
            body.location.z=.116*wave
            for k,arm in enumerate(arms):arm.rotation_euler.y=(1 if k==0 else -1)*wave*(1.27+.32*sin(pi*f/3))
            for eye in eyes:eye.scale.z=1-.94*math.exp(-((f-6)/.95)**2)
            if i<18 and f:
                for eye in eyes:eye.scale.z=.15
                joint.rotation_euler.x=.16
                for arm in arms:arm.rotation_euler.x=1.34
                render('bite%02d'%i,272,272,3.76)
                continue
            name='cook' if chef else 'hop'
            if i<18 or not f:render('guest%02d'%i,272,272,3.82 if chef or visitor else 3.76)
            if i>=18:render(name+'%02d'%f,272,272,3.82)
        clean(g)
if mode=='rooms':
    for i,c in enumerate(['37c1ca','ff9864','a98bee']):
        g=group()
        box(g,c,0,.86,-.011,2.8,.281,2.958,.26)
        box(g,'fff5d1',0,.712,.011,2.57,.173,2.741,.201)
        for j in range(5):box(g,c,(j-2)*.49,.598,-.528,.466,.121,1.6,.066)
        box(g,c,0,-.037,-1.188,2.81,2.18,.49,.196)
        box(g,iv,0,0,-.99,2.691,2.091,.221,.129)
        for d in [-1,1]:
            box(g,c,d*1.265,.044,-.394,.222,1.835,1.421,.1)
            ball(g,'ffcb52',1.261*d,-.895,.19,.113)
        box(g,white,0,.153,.11,1.314,.602,1.265,.215)
        box(g,'a0dcf9',0,.133,.682,1.345,.627,.223,.111)
        box(g,blue,0,.1,.8,.32,.187,.068,.034)
        box(g,'e8f6ff',0,-.284,-.687,.97,1.02,.511,.226)
        ball(g,white,0,-.293,-.352,.808,.827,.528)
        ring(g,c,0,-.361,-.097,.67,.132)
        ball(g,'53cdff',0,-.361,-.088,.553,.55,.061)
        for j in range(3):ball(g,white,.15+j*.072,-.78,.06+j*.17,.074-j*.014)
        flower(g,-.906,.508,.899,.26,c)
        box(g,'d2975c',.92,.471,.731,.532,.426,.119,.048)
        box(g,'67bb63',.91,.422,.896,.324,.297,.305,.063)
        for d in [-1,1]:ball(g,leaf,.91+d*.1,.417,1.146,.095,.097,.217,d*.67)
        render('room%d'%i,380,440,3.57)
        clean(g)
    for j in range(3):
        g=group(rot=(-.208,0,0))
        box(g,'fffef5',0,0,0,1.602,.94,1.795,.44)
        for d in [-1,1]:ball(g,'fffef5',d*.343,-.018,.471,.454,.45,.449)
        if j==1:
            for k in range(3):
                x=[.084,-.313,.36][k];z=[.012,.364,-.417][k]
                r=[.414,.215,.133][k]
                ball(g,'ad5d33',x,-.488,z,r,.108,r*.89)
            face(g,-.589,.06,.534)
            mouth(g,-.612,-.015,.66)
        if j==2:
            for k in range(8):
                t=k*.785
                ball(g,['4bc8ff','a3f3ff','c5fdff'][k%3],.511*cos(t),-.43,.46*sin(t),.312)
                ball(g,white,.511*cos(t)-.098,-.701,.46*sin(t)+.056,.073)
            ball(g,'84e4ff',0,-.64,0,.463)
            face(g,-1.091,.048,.551)
            mouth(g,-1.125,-.044,.622)
        render('tooth%d'%j,214,230,1.966)
        clean(g)
    for i in [0,7,18,19,8,3,15,13]:
        g=group(z=-.19,rot=(-.135,0,0))
        h=animal(i,g)
        for child in list(h.children):
            x,y,z=child.location
            if y<-.69 and z<-.105 and abs(x)<.55:
                b.data.objects.remove(child,do_unlink=True)
        ball(h,fur[i],0,-.26,-.532,1.169,.778,.797)
        for d in [-1,1]:ball(h,blush,d*.79,-.847,-.23,.14,.049,.076)
        box(h,'eb7584',0,-.913,-.689,1.869,.373,1.035,.183)
        box(h,'752944',0,-1.057,-.699,1.747,.212,.898,.103)
        ball(h,'fa7184',0,-1.169,-1.047,.623,.074,.111)
        render('smile%d'%i,610,664,3.262)
        clean(g)
if mode=='kitchen':
    for i in range(6):
        g=group(z=-.18,rot=(.275,0,0))
        ball(g,'3abfbb',0,0,-.285,1.578,1.494,.32)
        ball(g,iv,0,0,-.151,1.619,1.542,.249)
        ring(g,'ffbe33',0,0,-.071,1.47,.049)
        if i==0:
            for j,key in enumerate(['strawberry','grape','orange','leaf','banana','strawberry']):
                a=j*pi/3
                f=group(g,.798*sin(a),.728*cos(a),.374,rot=(0,.26*sin(a),.12))
                f.scale=(.48,)*3
                fruit(f,key)
        if i==1:
            ball(g,'e97724',0,0,.117,1.39,1.385,.215)
            ball(g,'ffbe33',0,0,.191,1.295,1.298,.189)
            for j in range(8):
                t=j*pi/4
                ball(g,'e13624',.883*sin(t),.887*cos(t),.339,.241,.235,.056)
                ball(g,'42b34f',.56*sin(t+.4),.52*cos(t+.4),.373,.146,.074,.048)
            ball(g,'e13624',0,0,.387,.273,.274,.055)
        if i==2:
            ball(g,'f45e45',0,0,.23,1.23,1.23,.635)
            for d in [-1,1]:ring(g,'ef633a',d*1.186,0,.418,.28,.081,(pi/2,0,0))
            ring(g,'f59046',0,0,.574,1.095,.105)
            ball(g,'ea4123',0,0,.526,1.1,1.11,.12)
            for j in range(4):
                ball(g,'52b548',.193*sin(j),.19*cos(j),.654,.145,.082,.063)
                box(g,iv,.609*sin(j*2),.59*cos(j*2),.641,.181,.182,.146,.034)
        if i==3:
            for k,col in enumerate(['ca7643','6fb13b','f45329','ffcf45','e39653']):
                l=group(g,0,0,.12+k*.154,rot=(0,0,.086*k))
                box(l,col,0,0,0,1.93,1.797,.276 if k in [0,4] else .143,.133)
                if k==4:box(l,'ffd395',0,0,.092,1.78,1.66,.133,.065)
        if i==4:
            for j in range(5):
                a=j*pi*.4; roll=group(g,.83*sin(a),.781*cos(a),.249)
                for col,r,z in [('20354b',.451,.0),('ffffff',.39,.019)]:
                    b.ops.mesh.primitive_cylinder_add(vertices=56,radius=r,depth=.466)
                    put(b.context.object,roll,(0,0,z),col)
                for k,col in enumerate([yellow,leaf,orange]):
                    box(roll,col,.123*sin(k*2),.125*cos(k*2),.275,.18,.182,.108,.052)
        if i==5:
            ball(g,'fcb84a',0,0,.13,1.27,1.217,.581)
            for j in range(24):
                a=j*pi/12;d=1.054-j%3*.179
                ball(g,[leaf,'e96e23','fffbc9'][j%3],d*sin(a),d*cos(a),.15+.55*(1-(d/1.26)**2)**.5,.088)
            ball(g,white,0,0,.621,.596,.512,.096)
            ball(g,yellow,0,0,.728,.256,.262,.166)
        render('plate%d'%i,432,312,3.42)
        clean(g)
if mode=='bath':
    g=group(rot=(-.252,0,0))
    box(g,'ffbc7a',0,.1,-1,9.8,1.23,.22,.09)
    box(g,'f5935d',0,.18,-1.11,9.75,.84,.126,.062)
    for d in [-1,1]:
        box(g,'fdb359',d*3.953,.22,-1.329,.239,.703,.483,.075)
    # Folded towels
    for i,col in enumerate(['52c6cc','fff8e3','ffa39b']):
        box(g,col,-3.145,-.05,-.712+i*.35,2.37-i*.16,1.09,.373,.175)
        box(g,'fff3b0',-3.642,-.585,-.712+i*.35,.19,.038,.31,.019)
    for d in [-1,1]:
        ball(g,'56b965',-3.012+d*.163,-.06,.341,.173,.148,.444,d*.537)
    flower(g,-3.01,-.139,.69,.432,'fff4cf')
    # Rubber duck
    ball(g,yellow,0,0,-.348,1.07,.645,.558)
    ball(g,yellow,-.154,-.06,.338,.786,.729,.77)
    ball(g,orange,-.176,-.713,.15,.383,.208,.151)
    for d in [-1,1]:
        ball(g,'ffce45',d*.812,-.296,-.239,.344,.269,.442,d*.611)
        ball(g,ink,d*.316-.154,-.72,.409,.072,.079,.117)
        ball(g,white,d*.316-.179,-.79,.45,.025)
        ball(g,blush,d*.493-.154,-.619,.231,.113,.072,.061)
    for i,col in enumerate([mint,pink]):
        x=2.49+i*1.04
        box(g,col,x,.065,-.256,.966,.787,1.276,.23)
        flower(g,x,-.345,-.254,.259,white)
        box(g,'ffffff',x,0,.405,.378,.387,.305,.073)
        box(g,'ffecba',x+.157,0,.587,.71,.272,.145,.068)
    for x,z,r in [(-1.47,.53,.25),(1.25,.73,.22),(1.61,.281,.128)]:
        ball(g,'85edff',x,.116,z,r)
        ball(g,white,x-r*.37,-r*.86+.116,z+r*.34,r*.245)
    render('bath',1080,342,10.1)
if mode=='pantry':
    # The order matches the pantry string in world.js.
    for i in range(35):
        g=group()
        if i==0:
            ball(g,'986941',0,0,0,.824,.33,.876)
            ball(g,'9ec745',0,-.11,0,.753,.344,.791)
            ball(g,'fff1a9',0,-.36,0,.338,.189,.378)
            for j in range(12):ball(g,ink,sin(j*pi/6)*.482,-.398,.521*cos(j*pi/6),.047)
        if i==1:
            ball(g,yellow,0,0,-.213,.651,.613,.761)
            for j in range(3):ball(g,leaf,(j-1)*.236,0,.678,.158,.175,.428,(j-1)*.51)
            for j in range(3):
                for k in [-1,0,1]:ball(g,orange,k*.287,-.572,-.24+j*.274-.219,.064)
        if i in [2,3,16,26]:
            col=['b87140','feb723','ed94a3','fcab23'][[2,3,16,26].index(i)]
            box(g,col,0,0,0,1.582,.814,1.409,.219)
            if i==2:
                box(g,'ffda9c',0,-.361,0,1.374,.202,1.21,.12)
                for d in [-1,1]:ball(g,'ffda9c',d*.329,-.239,.508,.407,.211,.272)
            else:
                for j in range(4):ball(g,'e17923' if i!=16 else 'ffe2d4',sin(j*1.57+.36)*.478,-.39,.373*cos(j*1.57+.36),.127,.054,.121)
        if i==4:
            for j in [-1,0,1]:ball(g,'3cb740',j*.34,0,-.133,.398,.489,.756,j*.159)
            ball(g,'329139',0,0,.712,.135,.113,.314,.18)
        if i==5:
            ball(g,'ffe5ce',0,0,-.245,.456,.467,.65)
            ball(g,'ac5f39',0,0,.279,.864,.831,.589)
        if i in [6,8,9,11,13]:
            c=['78a643','dc995d','d09047','fff5e4','fffeee','ffd788'][[6,8,9,11,13,18].index(i)]
            ball(g,c,0,0,0,.68,.641,.866,.24)
            if i==6:ball(g,'b53524',-.146,-.6,.105,.218,.124,.242)
            if i in [8,11]:
                for d in [-1,1]:ball(g,c,d*.349,-.273,-.083,.321,.462,.652,d*.327)
                ball(g,leaf,0,0,.763,.117,.133,.226,.164)
            if i==13:ball(g,yellow,0,-.58,-.06,.425,.185,.432)
            if i==18:ball(g,'ff757e',0,0,.516,.69,.62,.351)
        if i==7:
            for y in range(6):
                for x in range(3):ball(g,yellow,(x-1)*.201,-.13,-.558+y*.272,.16,.328,.171)
            for d in [-1,1]:ball(g,leaf,d*.389,0,-.391,.208,.26,.716,d*.43)
        if i==10:
            ball(g,'75bc4a',0,0,-.36,.19,.179,.513)
            for j in range(8):ball(g,'3aaa55',sin(j*2.4)*.517,cos(j*2.4)*.428,.239,.34)
            ball(g,'4fbd46',0,0,.557,.454)
        if i in [12,15,20,29]:
            for j in [-1,0,1] if i in [20,29] else [0]:
                ball(g,['53a835','76be3b','a6db45','ec8740','ffc143'][[12,15,20,29,34].index(i)],j*.398,0,0,.205 if j else .291,.257,.961,.53 if not j else -.31)
                for k in [-1,0,1]:ball(g,'c9e972' if i!=29 else 'fff6dd',j*.398+k*.198,-.209,k*.32,.128)
        if i==14:
            for j in range(2):
                for k,c in enumerate(['c76556','ffb28d','e77865']):box(g,c,0,0,j*.63+k*.18-.49,1.657,.38,.193,.067,.141)
        if i==17:
            ball(g,'ed4d34',0,0,0,.883,.661,.596)
            ball(g,'ffd2ac',0,-.462,.019,.431,.255,.334)
        if i==19:
            ball(g,white,0,0,.183,.676,.627,.683)
            ball(g,'5591db',0,0,-.197,.799,.823,.526)
        if i==21:
            ball(g,'238f4e',0,0,-.182,.32,.331,.829)
            for d in [-1,1]:ball(g,'32ae49',d*.381,0,.05,.211,.244,.478,d*.51)
            flower(g,.093,-.072,.622,.226,pink)
        if i==22:
            box(g,'fff2d8',0,0,0,1.64,.361,.431,.2,.56)
            for d in [-1,1]:
                for k in [-1,1]:ball(g,'fff1d6',d*.598+k*.085,0,-d*.386+k*.139,.247)
        if i==23:
            box(g,'faa528',0,0,-.173,1.329,1.092,1.378,.371)
            box(g,'98562e',0,0,.53,1.189,1,.262,.116)
            flower(g,0,-.555,-.077,.33,iv)
        if i==25:
            for j in range(8):
                a=j*pi/4;ball(g,[yellow,'ff91ad','faba29'][[24,25,27].index(i)],.56*sin(a),0,.56*cos(a),.221,.18,.388,a)
            ball(g,brown if i!=25 else yellow,0,-.214,0,.434)
        if i==28:
            ball(g,leaf,0,0,0,.876,.713,.876)
            ball(g,red,0,-.124,0,.815,.731,.793)
            for j in range(5):ball(g,ink,.51*sin(j*1.26),-.712,.51*cos(j*1.26),.066)
        if i==18:
            for j in range(13):
                a=j*.35
                ball(g,'ff8165' if j%3 else 'ffd49e',.56*cos(a),0,.565*sin(a),.159+.142*j/12)
            for d in [-1,1]:ball(g,'fc6742',.56+d*.115,-.06,-.283,.131,.211,.245,-.52*d)
        if i==24:
            for k in [-1,0,1]:
                stem=group(g,k*.338,0,0,rot=(0,k*.212,0))
                ball(stem,'d88223',0,0,0,.046,.047,.86)
                for j in range(6):ball(stem,yellow,.08*(-1)**j,0,.021+j*.14,.113,.116,.209,.562*(-1)**j)
            box(g,red,0,-.063,-.438,.955,.187,.163,.071)
        if i==27:
            for k in [-1,0,1]:
                seed=group(g,k*.46,0,.224 if not k else -.22,rot=(0,k*.461,0))
                ball(seed,'373451',0,0,0,.263,.206,.606)
                for d in [-1,1]:ball(seed,'fff1bf',d*.081,-.169,0,.034,.028,.444)
        if i==34:
            stem=group(g,rot=(0,.589,0))
            ball(stem,leaf,0,0,.127,.634,.249,.902)
            ball(stem,'c1e668',0,-.238,-.184,.066,.057,.827)
            for d in [-1,1]:
                for j in range(3):ball(stem,'bfe457',d*.208,-.226,.34-j*.31,.041,.055,.268,.94*d)
        if i==30:
            box(g,'294a42',0,0,0,1.63,.199,1.552,.153,.228)
        if i==31:
            ball(g,'ed7640',0,0,0,.699,.544,.819)
            for j in [-1,0,1]:ball(g,'ffb669',j*.328,-.438,.091,.108,.151,.401,j*.259)
        if i==32:
            box(g,'d3965e',0,0,0,1.531,.401,1.302,.216)
        if i==33:
            box(g,'def4fe',0,0,0,1.644,1.233,1.184,.117)
            for j in [-1,0,1]:box(g,'4cb2df',0,-.614,j*.337,1.586,.05,.087,.025)
        render('pan%02d'%i,170,170,2.22)
        clean(g)
