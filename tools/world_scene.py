"""Original 3D characters and backgrounds. Run with Blender 4.3 via render-world.sh."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.realpath(__file__)))
from garden_scene import *
s.cycles.samples=18
def clean(g):
    for ob in list(g.children_recursive)+[g]:b.data.objects.remove(ob,do_unlink=True)
def animal(kind, p):
    c=['fff7ed','ae6138','89b3e3','fffefa','ffba31','303951','ffaf57','ffad5b','c98849','fffefa','fff4d4','7ece61','b65b37','ffc64a','f6f6fe','bb8de1','62c9a1','d29455','fff4db','80d682'][kind]
    dark='343147'
    g=group(p,0,0,-.15)
    ball(g,c,0,0,0,1,.79,.925)
    if kind in [13,18]:
        for i in range(13):
            t=i*2*pi/13
            ball(g,'ff7438' if kind==13 else iv,.86*sin(t),.01,.86*cos(t),.307)
    if kind==16:
        ball(g,'ffe450',0,-.61,-.149,.82,.216,.681)
    for d in [-1,1]:
        if kind in [0,4,14,17]:
            a=.69 if kind==0 else .38
            ball(g,c,d*.535,0,.91,.245,.202,a,.39*d)
            ball(g,'ffa3a3',d*.535,-.143,.93,.15,.096,a*.8,.39*d)
        if kind in [1,2,3,8,9,12,13,15,18,19]:
            a=.56 if kind==2 else .326
            ec=dark if kind==3 else c
            ball(g,ec,d*.824,.08,.491,a,.21,a)
            if kind!=3:ball(g,'f39688',d*.852,-.092,.512,a*.66,.076,a*.66)
        if kind in [7,19,12]:
            box(g,c,d*.619,0,.63,.66,.58,.64,.145,.54*d)
            box(g,blush,d*.637,-.268,.717,.324,.096,.31,.044,.54*d)
            for k in range(3):
                ball(g,'ad512d',(k-1)*.173,-.515,.652,.047,.055,.152,(k-1)*.17)
        if kind in [3,9,6]:
            ball(g,dark if kind!=6 else brown,d*.45,-.635,.16,.28,.12,.30,d*.34)
        if kind in [1,5,10]:
            ball(g,iv if kind!=1 else 'ffd59d',d*.3,-.553,.085,.522,.242,.58,d*.37)
        if kind==6:
            ball(g,brown,d*.856,-.024,.247,.29,.39,.639,-d*.164)
        if kind in [4,9,19]:
            ball(g,'9b5c29' if kind==4 else yellow,d*.345,0,.964,.093,.103,.24,d*.15)
            if kind==4:ball(g,brown,d*.38,0,1.162,.118)
        if kind==14:
            for j in range(3):ball(g,dark,d*(.15+.152*j),-.481,.61,.069,.098,.207,d*.243)
        if kind in [10,16,19]:
            ball(g,red if kind!=19 else mint,d*.12,0,.888,.155,.191,.34,d*.38)
    for d in [-1,1]:
        eye=group(g,d*.388,-.776,.09)
        ball(eye,ink,0,0,0,.092,.07,.126)
        ball(eye,white,-.025,-.063,.044,.03)
        ball(g,blush,.605*d,-.652,-.103,.139,.068,.074)
    if kind in [4,9,15,17]:
        ball(g,'ffb285' if kind!=15 else 'd79de3',0,-.71,-.327,.64,.224,.392)
        for d in [-1,1]:ball(g,'8c4f55',d*.225,-.93,-.249,.049,.042,.071,-d*.27)
    elif kind==2:
        for i in range(9):ball(g,c,.008*i*i,-.754-i*.028,-.105-i*.084+.0038*i*i,.184-i*.007)
    elif kind in [5,10,16]:ball(g,orange,0,-.825,-.122,.25,.174,.139)
    else:
        if kind not in [0,11,18]:ball(g,'ffe5b6',0,-.713,-.201,.452,.193,.374)
        if kind!=11:ball(g,'a44e56' if kind in [0,7] else ink,0,-.89 if kind not in [0,18] else -.804,-.096,.089,.061,.063)
        if kind==12:box(g,white,0,-.9,-.371,.169,.061,.148,.03)
    if kind not in [2,5,10,16]:
        mouth(g,-.936 if kind not in [0,11,18] else -.778,-.164,.86)
    if kind==0:flower(g,-.684,-.434,.668,.199)
    return g
if mode=='faces':
    for i in range(20):
        g=group()
        animal(i,g)
        render('face%02d'%i,280,280,2.886 if i!=0 else 3.042)
        clean(g)
def fruit(p,key):
    if key=='grape':
        for r in range(4):
            for i in range(4-r):
                ball(p,['9949bd','8441bf','bd78f9'][i%3],(i-(3-r)/2)*.443,-.145*sin(i),.465-r*.41,.309)
    if key=='apple':
        for d in [-1,1]:ball(p,red,d*.262,0,0,.647,.72,.802,d*.15)
    if key in ['carrot','strawberry']:
        for i in range(13):
            z=i*.117-.89
            w=(.11+i*.025) if key=='carrot' else (.2+i*.05)
            ball(p,orange if key=='carrot' else red,0,0,z,w,w*.855,w*.65)
        if key=='strawberry':
            for j in range(3):
                for k in range(3+j):
                    x=(k-(2+j)*.5)*.224
                    z=-.475+j*.373
                    ball(p,'ffe59a',x,-((.412+j*.163)**2-x*x)**.5*.873,z,.049,.048,.073)
    if key in ['grape','strawberry','carrot','apple']:
        for d in [-1,1]:
            ball(p,leaf,d*.219,-.041,.847,.176,.16,.395,d*.87)
        ball(p,'589737',0,0,.899,.113,.107,.311)
    if key=='banana':
        for d in [-1,1]:
            for i in range(18):
                t=-1.13+i*.138
                ball(p,'ffce1a',.925*sin(t)+d*.071,d*.12,.725-.992*cos(t)+d*.17,.158+.068*cos(t))
            ball(p,brown,.945+d*.071,d*.123,.58+d*.17,.081)
    if key=='lemon':
        ball(p,yellow,0,0,0,.74,.737,1.016,.86)
        ball(p,leaf,.262,-.165,.768,.203,.135,.39,-.96)
    if key in ['puff','leaf']:
        for i in range(3):
            ball(p,['89d62f','62b343','69c531'][i],(i-1)*.461,i*.044,0,.388,.314,.855,(i-1)*.589)
        ball(p,'c8ed62',0,-.345,-.243,.057,.05,.618)
    if key=='fish':
        ball(p,'358fe4',0,0,0,.811,.531,.637)
        for d in [-1,1]:ball(p,blue,.806,0,d*.193,.203,.12,.45,d*.61)
        ball(p,iv,-.388,-.446,.093,.178)
        ball(p,ink,-.415,-.598,.094,.109)
        ball(p,'72ebf6',.227,-.47,-.118,.278,.088,.147,-.42)
    if key=='orange':
        ball(p,orange,0,0,0,.897,.865,.862)
        ball(p,leaf,.252,-.189,.823,.188,.101,.441,1.248)
    if key=='seed':
        ball(p,'9e5226',0,0,-.108,.686,.66,.89)
        ball(p,'6d351d',0,0,.361,.813,.745,.379)
        ball(p,brown,.05,0,.707,.107,.112,.259,.3)
    if key=='water':
        ball(p,'24aeff',0,0,-.246,.657,.601,.751)
        for i in range(6):ball(p,'24aeff',0,0,.2+i*.15,.523-i*.092)
        ball(p,'a8ecff',-.291,-.54,-.16,.091,.052,.204,.205)
    if key=='sun':
        ball(p,yellow,0,0,0,.695)
        for i in range(10):
            t=i*pi/5
            ball(p,'ff9920',.961*sin(t),0,.961*cos(t),.104,.092,.216,t)
        face(p,-.647,.05,.72);mouth(p,-.691,-.075,.78)
    if key=='soil':
        box(p,'cc6b3a',0,0,-.307,1.58,1.13,1.164,.258)
        box(p,'f99557',0,0,.12,1.79,1.317,.31,.129)
        for d in [-1,1]:ball(p,leaf,d*.244,0,.532,.241,.155,.493,d*.77)
        flower(p,0,-.585,-.416,.264)
    if key=='sprout':
        ball(p,'96d644',0,0,-.8,1,.656,.261)
        ball(p,leaf,0,0,-.211,.078,.096,.61)
        for d in [-1,1]:ball(p,leaf,d*.373,0,.343+d*.15,.298,.224,.589,d*1.009)
    if key=='flower':flower(p,0,0,0,.945,pink)
    if key=='star':
        for i in range(5):
            a=i*pi*.4
            box(p,yellow,.441*sin(a),0,.441*cos(a),.8,.653,.997,.229,a+.78)
        ball(p,yellow,0,-.051,0,.72,.405,.72)
        face(p,-.431,.06,.659);mouth(p,-.47,-.018,.62)
    if key=='blueberry':
        for x,y,z in [(-.44,-.01,-.31),(.414,-.005,-.35),(0,0,.42)]:ball(p,'4870ca',x,y,z,.525)
    if key=='tomato':
        ball(p,red,0,0,-.108,.902,.836,.826)
        for i in range(6):
            a=i*pi/3
            ball(p,leaf,.279*cos(a),.279*sin(a),.647,.244,.202,.129)
        ball(p,leaf,0,0,.813,.112,.11,.273)
    if key=='tooth':
        for d in [-1,1]:
            ball(p,iv,d*.327,0,.357,.611,.606,.703)
            ball(p,iv,d*.341,0,-.272,.38,.431,.75,-d*.12)
        face(p,-.613,.395,.948);mouth(p,-.626,.227,.79)
    if key=='soap':
        box(p,'ff99ac',0,0,-.151,1.83,1.05,1.096,.34,-.164)
        face(p,-.532,-.076,1);mouth(p,-.55,-.2,1.07)
        for x,z,r in [(-.592,.455,.26),(-.247,.811,.128),(.382,.586,.345)]:ball(p,'9de4fc',x,0,z,r)
if mode=='food':
    for i,key in enumerate('apple strawberry grape banana carrot leaf orange fish seed water sun soil sprout flower star lemon blueberry tomato tooth soap'.split()):
        g=group(rot=(0,-.17 if i in [1,3,8] else .25 if i==4 else 0,0))
        fruit(g,key)
        render('food%02d'%i,216,216,2.555)
        clean(g)
def fir(g,x,y,z,k,c=leaf):
    ball(g,brown,x,y,z+.43*k,.129*k,.129*k,.46*k)
    for i in range(3):
        r=(.61-.111*i)*k
        ball(g,c,x,y,z+(.68+.405*i)*k,r,r,.553*k)
def cloud(g,x,y,z,k=1):
    for i in [-1,0,1]:
        ball(g,white,x+.42*k*i,y,z-.122*k*abs(i),.488*k,.344*k,(.44-.125*abs(i))*k)
def landscape(g):
    for d in [-1,1]:
        ball(g,'72ced2',d*3.95,2,-1.57,3.8,1.64,2.57)
        ball(g,'8cd069',d*2.487,1,-1.953,3.89,1.12,2.41)
        fir(g,4.161*d,0,-.85,1.348,'239a7b')
        fir(g,3.346*d,0,-.792,.871,'47ba75')
        cloud(g,2.966*d,1,1.524*d*.165+1.431,.862)
    ball(g,'abe263',0,0,-1.929,8,3,1.66)
    for i in range(12):
        x=i*.835-4.583
        box(g,'ffe3b3',x,0,-.316,.22,.245,1.02,.098)
    for z in [-.48,-.19]:box(g,'ffcf88',0,.077,z,10,.18,.16,.059)
    ball(g,'96da5a',0,-1,-2.023,9,3,1.806)
    for i in range(10):
        x=i*.93-4.172
        flower(g,x,-1.36,-.514+.1*sin(i*7),.128,[white,pink,yellow][i%3])
if mode=='scene':
    g=group()
    landscape(g)
    render('scene-park',1380,612,10)
    clean(g)
    g=group()
    for d in [-1,1]:
        cloud(g,3.68*d,-.5,-.68,1.63)
        cloud(g,1.46*d,0,-1.08,1.7)
        cloud(g,3*d,1,1.123,.656)
    star=group(g,-3.803,-.667,.739)
    star.scale=(.674,)*3
    fruit(star,'star')
    ball(g,'ffe38b',3.39,0,.761,.858)
    moon=group(g,3.39,0,0)
    face(moon,-.834,.857,.714)
    mouth(moon,-.868,.763,.866)
    render('scene-dream',1320,530,10)
    clean(g)
    g=group(rot=(0,0,-.08))
    box(g,'a1ddfa',0,.39,.29,1.262,.644,1.47,.189)
    box(g,white,0,.39,1.036,1.323,.72,.158,.064)
    ball(g,blue,0,.389,1.135,.155,.145,.073)
    box(g,iv,0,-.17,-.742,1.018,1.093,.75,.219)
    ball(g,white,0,-.498,-.337,.836,.849,.62)
    ring(g,'78d4f3',0,-.506,.051,.741,.122)
    ball(g,'248fc5',0,-.483,.051,.624,.622,.082)
    render('scene-seat',288,288,2.62)
    clean(g)
    g=group()
    ball(g,'f6bc66',0,0,-.221,1.33,1.29,.699)
    ball(g,iv,0,0,.08,1.241,1.207,.385)
    ring(g,'faaf59',0,0,.176,1.242,.125)
    face(g,-1.221,-.169,1.29)
    mouth(g,-1.288,-.236,1.25)
    render('scene-bowl',520,314,3.08)
    clean(g)
    g=group()
    ball(g,'93cc45',0,0,-.096,1.46,1.02,.424)
    ball(g,'a56432',0,0,.002,1.26,.82,.419)
    ball(g,'633521',0,0,.142,1.091,.764,.354)
    for d in [-1,1]:
        for j in range(2):
            ball(g,'5da834',d*(1.14+j*.133),-.406,.04,.088,.098,.319,d*(.48+.673*j))
    render('scene-hole',336,156,3.143)
    clean(g)
    g=group()
    for d in [-1,1]:
        box(g,'ebbe7b',d*2.736,0,-.185,4.5,.643,.256,.088)
        for i in range(3):
            x=(1.78+i*.919)*d
            box(g,[mint,'fc9852',pink][i],x,0,.373,.737,.724,.894,.184)
            box(g,iv,x,0,.887,.733,.735,.175,.061)
            flower(g,x,-.384,.375,.166)
    box(g,'bbecfa',0,.4,.45,2.39,.281,2.814,.12)
    for i in [-1,0,1]:
        box(g,white,i*1.117,.198,.45,.108,.142,2.814,.052)
        if i:box(g,white,0,.198,.43+i*1.276,2.399,.142,.135,.056)
    cloud(g,.75,.027,.85,.346)
    render('scene-cafe',1200,448,10)
    clean(g)
if mode in ['story','house']:
    s.cycles.samples=34
    for version in range(2):
        g=group()
        if mode=='story':landscape(g)
        h=group(g,0,-.76,-.375 if mode=='story' else -1.114)
        box(h,'fff0cb',0,-.19,.645,3.146,1.66,2.24,.238)
        for d in [-1,1]:
            box(h,red,d*.904,-.192,2.02,2.467,2.11,.376,.112,d*.512)
            box(h,iv,d*.962,-1.024,.782,.924,.212,1.035,.105)
            box(h,'4bc0e9',d*.962,-1.11,.778,.724,.208,.864,.094)
            box(h,iv,d*.962,-1.226,.782,.083,.093,.925,.033)
            box(h,iv,d*.962,-1.227,.781,.802,.093,.095,.033)
        box(h,'fff0cb',0,-.18,1.756,1.25,1.52,.66,.13)
        box(h,red,0,-.238,2.302,.566,2.103,.503,.112,.785)
        box(h,'bb7246',0,-1.181,.291,.766,.17,1.61,.085)
        ball(h,yellow,.21,-1.284,.26,.094)
        flower(h,0,-1.321,1.524,.373, pink if version else yellow)
        if mode=='house':
            render('house',288,260,4.44)
            break
        sun=group(g,2.853,-.034,1.658)
        sun.scale=(.535,)*3
        fruit(sun,'star' if version else 'sun')
        for x in [-2.418,2.413]:
            a=group(g,x,-3.55,-.317)
            a.scale=(.731,)*3
            animal(8 if x>0 else 0,a)
        for d in [-1,1]:
            for j in range(3):
                flower(g,d*(.665+.366*j),-3.68,-1.006-j*.051,.196,'f97095' if d>0 or not version else '699cff')
        for d in [-1,1]:
            box(g,'f45b6b' if d<0 else blue,2.416*d,-3.653,-1.12,1.163,.67,1.216,.326)
        # Low camera tilt keeps the three targets aligned with their registered locations.
        render('story'+str(version),990,618,9)
        clean(g)

if mode=='pattern':
    g=group()
    for i,x in enumerate([-1.16,0,1.16]):
        for d in [-1,1]:
            ball(g,'35415d',x+d*.317,-.125,-.671,.222)
            ball(g,iv,x+d*.317,-.307,-.671,.097)
        box(g,[blue,yellow,red][i],x,0,-.307,1.115,.85,.611,.127)
        box(g,iv,x,-.042,-.039,1.106,.925,.106,.046)
        a=group(g,x,0,.363)
        a.scale=(.487,)*3
        fruit(a,'apple' if i!=1 else 'grape')
    for i in range(18):
        t=i*2*pi/18
        g.rotation_euler=(0,.038*sin(t*2),.344*sin(t))
        g.location.z=.058*cos(t*2)
        render('pattern%02d'%i,320,210,4.27)

if mode=='grove':
    for j,c in enumerate(['62bd47','199363','7ccc36','ff86ac','58b77b','56be41','ec6136','50b686']):
        g=group()
        if j==1:
            fir(g,0,0,-1.1,1.092,c)
        else:
            ball(g,'a55d38',0,0,-.36,.178,.174,.779)
            if j==4:
                for i in range(7):
                    a=group(g,0,0,.51,rot=(0,0,i*pi*2/7))
                    ball(a,c,.48,0,-.169,.567,.223,.17,.416)
                for x in [-.21,.21]:ball(g,'a85223',x,-.324,.109,.18)
            else:
                for i in [-1,1,0]:ball(g,c,i*.45,0,.526-.366*abs(i),.603,.578,.599)
                if j in [2,3,5,7]:
                    for x,z in [(-.655,.25),(.015,.79),(.372,-.04),(-.175,.088),(.646,.394)]:
                        if j in [3,7]:flower(g,x,-.56,z,.144,iv if j==3 else yellow)
                        else:ball(g,red if j==2 else orange,x,-.539,z,.164)
        render('grove'+str(j),248,248,2.48)
        clean(g)

if mode=='hello':
    g=group(z=-.286)
    head,ears,eyes,arm=bunny(g)
    for frame in range(30):
        t=frame*2*pi/30
        head.rotation_euler.y=.107*sin(t)
        head.rotation_euler.z=.17*cos(t)
        head.location.z=.989+.044*sin(t*2)
        arm.rotation_euler.y=-.927-.45*sin(3*t)
        for i,ear in enumerate(ears):
            ear.rotation_euler.y=(2*i-1)*(.347+.094*sin(t*2-i*.35))
        for eye in eyes:eye.scale.z=1-.94*math.exp(-((frame-22)/1.05)**2)
        render('hello%02d'%frame,228,250,3.48)
if mode=='portrait':
    g=group(z=1.91)
    landscape(g)
    # A deep meadow below the fence keeps the play area clear.
    ball(g,'9ce258',0,-1.26,-4.198,11,3.464,3.667)
    render('portrait-park',768,1152,10)
    clean(g)
    g=group()
    for d in [-1,1]:
        cloud(g,3.68*d,-.5,-5.34,1.63)
        cloud(g,1.46*d,0,-5.91,1.7)
        cloud(g,3*d,1,4.582,.656)
    star=group(g,-3.796,-.667,5.794)
    star.scale=(.674,)*3
    fruit(star,'star')
    ball(g,'ffe38b',3.29,0,5.847,.886)
    render('portrait-dream',768,1152,10)
