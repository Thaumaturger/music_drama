import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib
a=sys.argv[sys.argv.index('--')+1:]; SH,W,SP,out=a[0],int(a[1]),int(a[2]),a[3]; POSES=[int(x) for x in a[4].split(',')] if ',' in a[4] or '-' not in a[4] else list(range(*[int(x) for x in a[4].split('-')]))
PIECES=[]; BURN={}
def cl(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def back(x): x=cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def mixc(cs,u):
    u=cl(u,0,len(cs)-1); i=min(int(u),len(cs)-2); f=u-i; return tuple(lerp(p,q,f) for p,q in zip(cs[i],cs[i+1]))
def setcol(m,c):
    r=[n for n in m.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp.elements; r[0].color=(*[x*.72 for x in c],1); r[1].color=(*[min(1,x*1.12) for x in c],1)
def pc(loc=(0,0,0),parent=None,sway=0,ph=0):
    e=empty(loc); e.parent=parent; e['s']=sway; e['p']=ph; PIECES.append([e,V(loc),0.0,sway,ph]); return e
def poly(pts,par,m,dy=0,ext=.012,holes=()):
    c=bpy.data.curves.new('cut','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext
    for q in [pts,*holes]:
        s=c.splines.new('POLY'); s.points.add(len(q)-1)
        for p,v in zip(s.points,q): p.co=(v[0],v[1],0,1)
        s.use_cyclic_u=True
    c.materials.append(m); o=bpy.data.objects.new('cut',c); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,dy,0); o.parent=par; return o
disc=lambda x,z,r,n=48:[(x+math.cos(2*math.pi*i/n)*r,z+math.sin(2*math.pi*i/n)*r) for i in range(n)]
rect=lambda x0,z0,x1,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
COL=[(.035,.022,.022),(.20,.035,.022),(.42,.055,.025),(.68,.12,.025),(.90,.26,.04),(.97,.48,.10),(.99,.72,.28)]
def mat(k,burn=False):
    n=f'L{k}'; 
    if n in lib.M: return lib.M[n]
    return paper(n,COL[k],trans=.45 if k else .1,crinkle=.12,scale=3,burn=((.6,k*.62,-.6),-3,2.6) if burn else None)
ink=lambda:lib.M.get('ink2') or paper('ink2',(.022,.015,.017),trans=0,crinkle=.1)
def frond(L,az):
    up=[];dn=[];N=14
    for i in range(N+1):
        t=i/N; px=math.cos(az)*L*t; pz=math.sin(az)*L*t-L*.55*t*t; w=L*.17*math.sin(math.pi*min(1,t*.9+.08)); up+=[(px+w*.25,pz+w),(px+L*.05,pz+w*.12)]; dn+=[(px+w*.25,pz-w),(px+L*.05,pz-w*.12)]
    return up+dn[::-1]
def palm2(x,z,h,m,par,y=0,b=0,w=.09,ph=0):
    e=pc((x,y,z),par,.022,ph); poly([(-w*1.5,-1.2),(w*1.5,-1.2),(b*.5+w,h*.55),(b+w*.6,h),(b-w*.6,h),(b*.5-w,h*.55)],e,m); t=pc((b,0,h),e,.05,ph+.6)
    for q in range(8): poly(frond(h*.46,math.radians(-28+q*32)),t,m,.004*q,.006)
    return e
def reeds(x0,x1,z,n,m,par,r,h=.9,y=0):
    for _ in range(n): x=r.uniform(x0,x1); H=h*r.uniform(.45,1.2); poly([(x-.045,z-.6),(x+.045,z-.6),(x+r.uniform(-.22,.22),z+H)],par,m,y,.005)
def heli2(loc,s,par=None,m=None):
    e=pc(loc,par,.03,loc[0]); m=m or ink(); P=lambda q:[(x*s,z*s) for x,z in q]
    poly(P([(-.5,0),(-.46,.12),(-.3,.21),(.08,.21),(.28,.1),(1.05,.13),(1.14,.32),(1.22,.32),(1.18,.05),(.3,-.06),(.12,-.16),(-.32,-.16)]),e,m,holes=[P([(-.40,.03),(-.36,.12),(-.26,.155),(-.22,.155),(-.22,.03)]),P([(-.17,-.08),(-.17,.15),(.03,.15),(.03,-.08)])])
    poly(P([(-.12,.2),(-.06,.2),(-.06,.36),(-.12,.36)]),e,m); poly(P([(-.42,-.27),(.24,-.27),(.24,-.245),(-.42,-.245)]),e,m)
    for x in(-.24,.06): poly(P([(x,-.14),(x+.03,-.14),(x+.03,-.26),(x,-.26)]),e,m)
    r=empty((-.09*s,-.02,.355*s)); r.parent=e; poly(P([(-1.0,-.012),(1.0,.0),(1.0,.022),(-1.0,.018)]),r,m); t=empty((1.17*s,-.03,.25*s)); t.parent=e; poly(P([(-.015,-.17),(.015,-.17),(.015,.17),(-.015,.17)]),t,m); e['rotor']=r.name; e['tail']=t.name; HEL.append((e,r,t)); return e
HEL=[]
def person(x,z,h,m,par,hat=0,y=0,arms=0,ph=0,skirt=0):
    e=pc((x,y,z),par,.03,ph); s=h
    if skirt: poly([(-.13*s,0),(.13*s,0),(.07*s,.45*s),(.10*s,.78*s),(-.10*s,.78*s),(-.07*s,.45*s)],e,m)
    else:
        poly([(-.10*s,0),(-.02*s,0),(0,.36*s),(.02*s,0),(.10*s,0),(.09*s,.45*s),(.12*s,.76*s),(-.12*s,.76*s),(-.09*s,.45*s)],e,m)
    poly(disc(0,.88*s,.095*s,20),e,m)
    if hat==1: poly([(-.24*s,.90*s),(.24*s,.90*s),(0,1.10*s)],e,m,-.015)
    if hat==2: poly([(-.14*s,.89*s),(.14*s,.89*s),(.11*s,.99*s),(0,1.03*s),(-.11*s,.99*s)],e,m,-.015)
    if arms:
        for sg in(-1,1): poly([(sg*.10*s,.74*s),(sg*.13*s,.66*s),(sg*.30*s,.98*s),(sg*.26*s,1.0*s)],e,m)
    return e
def patrol(loc,s=1,crew=5,par=None):
    e=pc(loc,par,.018,0); m=ink(); P=lambda q:[(x*s,z*s) for x,z in q]
    poly(P([(-1.35,.32),(1.15,.24),(1.05,-.08),(-1.0,-.08)]),e,m); poly(P(rect(-.10,.80,.86,.87)),e,m); poly(P([(.02,.24),(.58,.24),(.58,.46),(.10,.50)]),e,m)
    for x in(-.02,.38,.78): poly(P(rect(x-.015,.24,x+.015,.82)),e,m)
    poly(P(rect(.88,.24,.90,1.22)),e,m); fl=pc((.90*s,0,1.06*s),e,.12,1); poly(P([(0,.15),(.26,.12),(.24,.0),(0,.01)]),fl,lib.M.get('flag') or paper('flag',(.80,.10,.04),trans=.4,crinkle=.1)); poly(P([(-1.02,.3),(-.98,.3),(-1.16,.52),(-1.2,.5)]),e,m)
    poly(P(disc(.94,1.24,.055,14)),e,lib.M.get('lamp') or glow('lamp',(1,.50,.12),6),-.02); C=[]
    for i,(x,hh) in enumerate([(-.62,.60),(.20,.56),(.62,.55),(-.30,.55),(-.98,.52)][:crew]): C.append(person(x*s,.26*s,hh*s,m,e,hat=2 if i in(0,2) else 0,y=.02,ph=i))
    return e,C
def flames(x,z,h,par,n=1,y=0,sd=0,sp=.3):
    ms=[lib.M.get('fa') or paper('fa',(.80,.05,.008),trans=.5,emit=.5,crinkle=.1),lib.M.get('fb') or paper('fb',(1,.25,.012),trans=.5,emit=.8,crinkle=.1),lib.M.get('fc') or paper('fc',(1,.62,.12),trans=.5,emit=1.0,crinkle=.1)]; r=random.Random(sd)
    for i in range(n):
        e=pc((x+(i-(n-1)/2)*sp+r.uniform(-.05,.05),y,z),par,.0,r.uniform(0,6)); H0=h*r.uniform(.65,1.15); FL.append((e,r.random()))
        for k,m in enumerate(ms):
            H=H0*(1-.27*k); w=H*.30; L=[];Q=[]
            for j in range(15): t=j/14; hf=w*math.sin(math.pi*min(1,t*.93+.03))**.8*(1-t)**.5; c=w*.4*math.sin(t*4.4+sd+i)*t; L.append((c-hf,H*t)); Q.append((c+hf,H*t))
            poly(L+Q[::-1],e,m,-.02*k,.006)
FL=[]
def text(s,loc,size,m,par=None,ext=.02,font='C:/Windows/Fonts/msjhbd.ttc',off=0):
    c=bpy.data.curves.new('txt','FONT'); c.body=s; c.font=bpy.data.fonts.load(font,check_existing=True); c.size=size; c.extrude=ext; c.offset=off; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m); o=bpy.data.objects.new('txt',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(math.pi/2,0,0); o.parent=par; return o
def rig(cam=(0,-13.2,.3),tgt=(.25,2,0),lens=42,n=7,top=170,front=900,sun=900):
    e=empty(); c=camera(cam,tgt,lens,(0,1.0,0),9); c.parent=e; LT=[]
    for k in range(n):
        o=light('AREA',(0,k*.62+.35,8.5),top,(1,.62,.32),8,(0,k*.62+.35,0)); o.data.shape='RECTANGLE'; o.data.size=16; o.data.size_y=.25; o.parent=e; LT.append(o)
    for l,en,c0,sz,t in(((0,17,1.5),sun*5.2,(1,.74,.42),16,(0,0,.6)),((-6,-8,7),front,(1,.85,.7),3,(0,0,0))): o=light('AREA',l,en,c0,sz,t); o.parent=e; LT.append(o)
    for o in LT: o['e']=o.data.energy
    return e,LT
def hole(k,r,ph,flat=.80):
    f=1-k*.085; cx,cz=.154*k,.2+k*.10; H=[]
    for i in range(150):
        t=2*math.pi*i/150; rad=1+.055*math.sin(5*t+ph)+.04*math.sin(9*t+ph*2)+.025*math.sin(17*t); X=7.3*f*math.copysign(abs(math.cos(t))**.8,math.cos(t))*rad; Z=4.0*f*math.copysign(abs(math.sin(t))**.8,math.sin(t))*rad
        if Z<0: Z*=flat
        H.append((cx+X,cz+Z))
    return H,f,cx
def cave(burn=False,palms=True):
    r=random.Random(11); E=[]
    for k in range(7):
        e=pc((0,k*.62,0)); E.append(e); m=mat(k,burn); H,f,cx=hole(k,r,r.uniform(0,6)); poly([(-14,-9),(14,-9),(14,10),(-14,10)],e,m,0,.02,[H]); base=min(p[1] for p in H)
        if k<6 and palms:
            for q in range(4 if k<4 else 3): palm2(cx+(1 if q%2 else -1)*f*r.uniform(3.9,6.6),base+.1,(3.5-k*.42)*r.uniform(.7,1.08),m,e,-.04,r.uniform(-.6,.6),.1*(1-k*.09),r.uniform(0,6))
            for sg in(-1,1): reeds(*sorted((cx+sg*1.7*f,cx+sg*6.6*f)),base,20,m,e,r,.95*(1-k*.1),-.03)
    return E
def sky(col=(1,.86,.56),emit=.35,y=5.95,par=None,burn=False):
    m=paper('sky',col,trans=.6,crinkle=.1,emit=emit,burn=((.6,y,-.6),-3,2.6) if burn else None); o=box((0,y,1),(60,.04,30),m,par); return m
def sunp(loc,r,par=None,burn=False,col=(1,.20,.012)):
    e=pc(loc,par); m=paper('sunC',col,trans=.5,crinkle=.1,emit=.22,burn=((.6,loc[1],-.6),-3,2.6) if burn else None); poly(disc(0,0,r,90),e,m); return e
def temple2(loc,s,par,m,parts=6):
    e=pc(loc,par); z=0
    for w,h in [(1.9,.25),(1.5,.3),(1.1,.32),(.75,.34),(.42,.4),(.16,.45)]:
        poly([(-w*s,z*s),(w*s,z*s),(w*.86*s,(z+h)*s),(-w*.86*s,(z+h)*s)],e,m); 
        z+=h
    return e
def riverV(par,y,burn=False):
    m=paper('riv',(1,.80,.40),trans=.5,crinkle=.1,emit=.5); L=[];Q=[]
    for i in range(40): t=i/39; z=-3.9+2.75*t; c=1.2*math.sin(t*6.2)*(1-t)*.9+1.2*t; w=1.5*(1-t)**1.6+.06; L.append((c-w,z)); Q.append((c+w,z))
    e=pc((0,y,0),par); poly(L+Q[::-1],e,m,0,.01); return e
def sparkle(n,bx,name='sp'):
    return sparks(n,bx,glow('spk',(1,.13,.006),4),(.010,.034))
POSE=None; TOTAL=0; EXTRA=lambda f,q:None; LTS=[]; BOIL=1
def shot_open():
    global POSE,TOTAL,LTS; TOTAL=120; reset(); E=cave(); sky(); S=sunp((1.3,4.94,1.55),1.75); T=temple2((1.3,4.09,-1.45),1,None,paper('tmp',(.62,.10,.03),crinkle=.1)); Rv=riverV(None,.42); B,_=patrol((-.05,.30,-2.35),.62,3); R_,LTS=rig()
    hs=[heli2((x,y,z),s) for x,y,z,s in((9,3.7,2.35,1.15),(11.5,4.2,2.75,.8),(12.6,4.0,2.0,.7))]; tt=pc((0,-.9,0)); tm=paper('ttl',(1,.88,.62),trans=.2,crinkle=.12,emit=.12); poly([(-3.55,-.80),(3.5,-.86),(3.6,.80),(-3.5,.86)],tt,paper('board',(.035,.022,.022),trans=.05,crinkle=.15),.05); text('現代啟示錄',(0,0,.16),1.12,tm,tt); text('APOCALYPSE NOW',(0,0,-.55),.36,tm,tt)
    for x in(-2.9,2.9): poly(rect(x-.012,.7,x+.012,9),tt,tm,.04,.004)
    def P(f,q,M):
        for k,e in enumerate(E): t=back((f-2-(6-k)*4)/11); M(e,((1-t)*(24 if k%2 else -24),0,0))
        M(S,(0,0,(1-ease((f-26)/26))*-9)); t=back((f-30)/12); M(T,(0,0,(1-t)*-7)); t=back((f-34)/12); M(Rv,(0,0,(1-t)*-4)); M(B,((1-ease((f-40)/34))*5.2*0+.9*(1-ease((f-44)/50)),0,(1-back((f-40)/10))*-3))
        for i,h in enumerate(hs): M(h,(-ease((f-46-i*3)/52)*[9.0,9.4,14.6][i],0,.12*math.sin(f*.35+i)))
        t=back((f-88)/13); M(tt,(.0,0,.75+(1-t)*6.5))
        return cl(.12+f/34,0,1)
    POSE=P
def shot_river():
    global POSE,TOTAL,LTS; TOTAL=250; reset(); r=random.Random(4); rg,LTS=rig(cam=(0,-13.2,.55),tgt=(0,2,.25),n=8,top=150); XS=[0,-15,-30,-45,-60]; x0,x1=-74,12
    sk=sky(par=rg); SU=sunp((1.6,5.2,1.5),1.7,rg); H,f,cx=hole(0,r,1.2,.9); fr=pc((0,-.9,0),rg); poly([(-14,-9),(14,-9),(14,10),(-14,10)],fr,ink(),0,.02,[[(x*.90,z*.93+.12) for x,z in H]])
    LY=[]
    for k,(b,am) in {5:(-.55,.42),4:(-.85,.36),3:(-1.15,.30),2:(-1.5,.22)}.items():
        e=pc((0,k*.62,0)); m=mat(k); n=360; top=[(lerp(x0,x1,i/n),b+am*(math.sin(i*.21+k)+.6*math.sin(i*.093+k*2)+.3*math.sin(i*.57))) for i in range(n+1)]; poly(top+[(x1,-9),(x0,-9)],e,m,0,.02); LY.append(m)
        for x in [lerp(x0,x1,(i+r.random())/ (26 if k<5 else 20)) for i in range(26 if k<5 else 20)]:
            if min(abs(x-c) for c in XS)<(3.4 if k<4 else 2.2): continue
            palm2(x,b-.1,r.uniform(1.7,2.9)*(1.05-.1*(k-2)),m,e,-.04,r.uniform(-.5,.5),.075,r.uniform(0,6))
    wm=[paper('w0',(.98,.72,.34),trans=.4,crinkle=.1,emit=.12),paper('w1',(.90,.52,.18),trans=.4,crinkle=.1),paper('w2',(.70,.30,.09),trans=.3,crinkle=.1)]; WV=[]
    for i,(y,z,am,per) in enumerate([(.95,-1.62,.10,.9),(.62,-1.95,.13,1.15),(-.05,-2.45,.16,1.4)]):
        e=pc((0,y,z)); n=int((x1-x0)/per*8); poly([(x0+(x1-x0)*j/n,am*abs(math.sin(math.pi*(x0+(x1-x0)*j/n)/per))**.8) for j in range(n+1)]+[(x1,-6),(x0,-6)],e,wm[i],0,.012); WV.append(e)
    B,C=patrol((0,.35,-2.1),.95,5); m2=mat(1); I=ink()
    def sta(i,y=1.42,z=-1.5): return pc((XS[i],y,z))
    # 1 beach village, smoke and fire, helicopters
    s=sta(0)
    for x,w in((-2.9,.8),(-1.5,.95),(2.6,.85)):
        h=pc((x,0,.1),s); poly(rect(-w*.7,.35,w*.7,.95),h,m2,0,.012,[rect(-.13,.36,.13,.78)]); poly([(-w,.9),(w,.9),(w*.45,1.5),(-w*.45,1.5)],h,m2,-.03)
        for q in(-.6,-.2,.2,.6): poly(rect(w*q-.03,-.6,w*q+.03,.4),h,m2)
    flames(1.0,.0,1.0,s,3,-.05,3); palm2(4.2,-.3,3.0,m2,s,0,.4); hh=[heli2((x,1.1,z),q,s) for x,z,q in((.3,2.75,1.0),(3.4,3.15,.72),(-2.2,3.25,.66))]
    # 2 show stage with searchlights and crowd
    s=sta(1); bm=paper('beam',(1,.80,.42),trans=.75,crinkle=.05,emit=.2); beams=[]
    for x,an in((-2.3,-.42),(2.3,.42),(3.4,.75),(-3.4,-.75)): e=pc((x,.35,1.0),s,.10,x); e.rotation_euler.y=an; beams.append((e,an)); poly([(-.08,0),(.08,0),(.42,4.6),(-.42,4.6)],e,bm,0,.004)
    poly([(-2.9,.5),(2.9,.5),(2.9,.82),(-2.9,.82)],s,I); [poly(rect(x-.05,-.6,x+.05,.5),s,I) for x in(-2.6,-1.3,0,1.3,2.6)]
    arch=[(math.cos(math.pi*i/30)*2.6,.8+math.sin(math.pi*i/30)*2.25) for i in range(31)]; ain=[(math.cos(math.pi*i/30)*2.35,.8+math.sin(math.pi*i/30)*2.0) for i in range(31)]; poly(arch+ain[::-1],s,mat(1),.05)
    lit=glow('bulb',(1,.62,.22),7); [poly(disc(math.cos(math.pi*i/14)*2.47,.8+math.sin(math.pi*i/14)*2.12,.055,12),s,lit,.02,.006) for i in range(15)]
    st=pc((0,-.06,2.55),s,.05); poly([(math.cos(math.pi/2+math.pi*i/5)*(.42 if i%2==0 else .17),math.sin(math.pi/2+math.pi*i/5)*(.42 if i%2==0 else .17)) for i in range(10)],st,lit if 0 else paper('gst',(1,.70,.18),trans=.4,emit=.7,crinkle=.1))
    [person(x,.82,1.15,I,s,skirt=1,arms=1,y=-.03,ph=x*2) for x in(-1.1,0,1.1)]; [person(-3.2+i*.42,-.42+.08*(i%2),.85,I,s,hat=2*(i%2),arms=i%3==0,y=-.28-.02*(i%2),ph=i) for i in range(16)]
    # 3 the sampan
    s=pc((XS[2]+2.1,1.15,-1.50)); sm=paper('smp',(.045,.02,.018),trans=.05,crinkle=.1); poly([(-1.75,.42),(-1.2,.20),(1.2,.20),(1.75,.46),(1.25,-.12),(-1.25,-.12)],s,sm); poly([(-.55,.2)]+[(-.55+1.1*i/12,.2+.62*math.sin(math.pi*i/12)**.6) for i in range(13)]+[(.55,.2)],s,sm,.02)
    for x,h,ht in((-1.05,.78,1),(.85,.72,1),(1.2,.5,0)): person(x,.2,h,sm,s,hat=ht,y=.03,ph=x)
    for x in(-.72,.62): poly([(x-.13,.2),(x+.13,.2),(x+.17,.42),(x-.17,.42)],s,sm,-.02)
    SAMP=s
    # 4 the bridge under fire
    s=sta(3,1.9,-1.55); 
    for x in(-3.0,1.6): poly([(x-.16,-1),(x+.16,-1),(x+.10,3.3),(x-.10,3.3)],s,I); poly(rect(x-.3,2.6,x+.3,2.72),s,I)
    poly([(-7,.95),(-1.1,.95),(-.95,1.05),(-1.05,1.12),(-7,1.12)],s,I); poly([(.35,1.0),(7,.95),(7,1.12),(.5,1.14)],s,I); cab=lambda t:(lerp(-3.0,1.6,t),3.2-1.7*4*t*(1-t))
    def cable(fn,n=26):
        P=[fn(i/n) for i in range(n+1)]; poly([(x,z+.02) for x,z in P]+[(x,z-.025) for x,z in P[::-1]],s,I,-.01,.006)
        for i,(x,z) in enumerate(P):
            if i%2==0: poly(disc(x,z-.09,.05,10),s,lit,-.03,.006)
    cable(cab); cable(lambda t:(lerp(-7,-3.0,t),1.1+2.1*t*t)); cable(lambda t:(lerp(1.6,7,t),1.1+2.1*(1-t)**2))
    flames(-.35,.55,1.25,s,4,-.05,8,.38); flames(3.6,1.1,.8,s,2,-.05,5); flames(-5,1.1,.7,s,2,-.05,6)
    # 5 the compound
    s=sta(4,1.75,-1.55); temple2((0,.35,0),1.65,s,paper('cmp',(.46,.05,.022),trans=.35,crinkle=.12)); [poly(rect(x-.05,-.8,x+.05,1.5),s,I) for x in(-3.6,3.6)]; flames(-3.6,1.45,.75,s,1,-.03,1); flames(3.6,1.45,.75,s,1,-.03,2)
    [person(-3.1+i*.44,-.30+.05*(i%2),.92,I,s,y=-.3-.02*(i%2),ph=i) for i in range(15)]; [person(-1.35+i*.9,.42,.62,I,s,y=-.12,ph=i*2) for i in range(4)]; person(0,1.06*1.0+.0,.72,I,s,y=-.05)
    lab=['基爾戈的海灘','勞軍表演','舢舨','杜隆橋','寇茲基地']; SG=[]; cr=paper('sgn',(1,.88,.62),trans=.2,crinkle=.12,emit=.30)
    for i,t in enumerate(lab):
        w=.36*len(t)+.75; e=pc((XS[i],-.35,0),None,.012,i); poly([(-w,-.40),(w,-.44),(w+.05,.42),(-w-.04,.40)],e,cr,.03); [poly(rect(x-.01,.35,x+.01,8),e,cr,.05,.003) for x in(-w*.75,w*.75)]; poly(disc(-w+.42,0,.29,30),e,paper('num',(.80,.13,.03),trans=.1,crinkle=.1)); text(str(i+1),(-w+.42,-.03,-.0),.40,cr,e); text(t,(.26,0,0),.60,ink(),e); SG.append(e)
    HOLD,GO=30,25; seg=HOLD+GO; SK=[(1,.86,.56),(.99,.62,.26),(.96,.44,.15),(.20,.085,.09),(.62,.075,.03)]; SC=[(1,.20,.012),(1,.17,.01),(.92,.10,.008),(.55,.09,.03),(1,.26,.015)]
    def P(f,q,M):
        i=min(4,f//seg); u=i+ease((f-i*seg-HOLD)/GO) if i<4 else 4; x=-15*u; rg.location=(x,0,0); mx=.965*0
        setcol(sk,mixc(SK,u)); setcol(lib.M['sunC'],mixc(SC,u)); d=mixc([(1,1,1),(.9,.8,.75),(.8,.62,.55),(.34,.24,.27),(.62,.34,.28)],u)
        for k in(5,4,3,2): setcol(mat(k),tuple(a*b for a,b in zip(COL[k],d)))
        for w,c in zip(wm,[(.98,.72,.34),(.90,.52,.18),(.70,.30,.09)]): setcol(w,tuple(a*b for a,b in zip(c,d)))
        mv=1 if 0<(f-i*seg-HOLD)/GO<1 and i<4 else 0; M(B,(x-1.15,0,.05*math.sin(f*.5)+.03*mv)); M(SU,(-.5+u*.25,0,.35-u*.42)); 
        for j,e in enumerate(WV): M(e,([.25,-.35,.5][j]*math.sin(f*.22+j),0,.03*math.sin(f*.4+j)))
        for j,h in enumerate(hh): M(h,(-(f*.05),0,.1*math.sin(f*.33+j)))
        M(SAMP,(.12*math.sin(f*.1),0,.05*math.sin(f*.45+1)))
        for j,e in enumerate(SG):
            t0=j*seg-(8 if j else -5); up=j*seg+HOLD+1; t=back((f-t0)/10)-(ease((f-up)/8) if j<4 else 0); M(e,(0,0,2.42+(1-t)*4.5))
        # the crew shrinks on the way up the river
        for j,at in((4,3*seg+HOLD+2),(3,3*seg+HOLD+13)): k=ease((f-at)/5); M(C[j],(0,0,-1.4*k))
        return lerp(1,.62,cl(1-abs(u-3)))
    POSE=P
def shot_heli():
    global POSE,TOTAL,LTS; TOTAL=92; reset(); r=random.Random(9); rg,LTS=rig(tgt=(0,2,.35)); sky((.99,.62,.22),.35); S=sunp((.6,5.2,1.1),3.1,None,col=(1,.15,.008)); H,f,cx=hole(0,r,.4,.9); fr=pc((0,-.6,0)); poly([(-14,-9),(14,-9),(14,10),(-14,10)],fr,ink(),0,.02,[[(x*.93,z*.95+.1) for x,z in H]])
    WV=[]
    for i,(y,z,am,per,k) in enumerate([(4.3,-1.35,.10,.8,5),(3.4,-1.7,.14,1.05,4),(2.5,-2.05,.17,1.3,3),(1.4,-2.45,.2,1.6,2),(.4,-2.9,.24,1.9,1)]):
        e=pc((0,y,z)); n=int(40/per*8); poly([(-20+40*j/n,am*abs(math.sin(math.pi*(-20+40*j/n)/per))**.8) for j in range(n+1)]+[(20,-6),(-20,-6)],e,mat(k),0,.012); WV.append(e)
    F=[(6.6,4.6,2.9,.62,.105),(8.0,4.5,2.25,.55,.10),(7.2,4.4,1.7,.60,.11),(9.4,3.9,2.55,.8,.135),(8.6,3.7,.95,.85,.14),(11,2.6,1.9,1.35,.20),(13.6,1.6,.35,1.9,.265)]; hs=[heli2(q[:3],q[3]*1.15) for q in F]
    def P(f,q,M):
        for i,(h,s) in enumerate(zip(hs,F)): M(h,(-s[4]*f*1.12+1.5,0,.12*math.sin(f*.31+i*1.3)))
        for j,e in enumerate(WV): M(e,((.10+.05*j)*f*.35*(1),0,.05*math.sin(f*.5+j)))
        M(S,(0,0,.1)); return 1
    POSE=P
def shot_village():
    global POSE,TOTAL,LTS; TOTAL=80; reset(); r=random.Random(21); rg,LTS=rig(tgt=(0,2,.3)); sk=sky((1,.93,.74),.42); S=sunp((3.2,5.3,2.3),.85,None,col=(1,.74,.34)); H,f,cx=hole(0,r,2.0,.9); fr=pc((0,-.6,0)); poly([(-14,-9),(14,-9),(14,10),(-14,10)],fr,mat(1),0,.02,[[(x*.93,z*.95+.1) for x,z in H]])
    G=[(.50,.46,.24),(.70,.58,.28),(.84,.70,.38),(.93,.80,.50)]; gm=[paper(f'g{i}',c,trans=.4,crinkle=.12,scale=3) for i,c in enumerate(G)]; PL=[]
    for i,(y,b,am) in enumerate([(1.0,-2.15,.10),(2.0,-1.6,.16),(3.0,-1.15,.22),(4.0,-.75,.28)]):
        e=pc((0,y,0)); poly([(-20+j*.5,b+am*(math.sin(j*.33+i)+.5*math.sin(j*.71+i))) for j in range(81)]+[(20,-9),(-20,-9)],e,gm[i],0,.02)
        for sg in(-1,1): PL.append(palm2(sg*r.uniform(4.1,5.6)+i*.3*sg,b,3.1-.32*i,gm[i],e,-.04,-.5*sg,.085,r.uniform(0,6)))
        if i>1: PL.append(palm2(r.uniform(-3,-1.4)*(1 if i==2 else .4),b,2.0-.2*i,gm[i],e,-.04,.3,.06,2))
    d=paper('dk',(.17,.07,.035),trans=.15,crinkle=.1); s=pc((-.6,1.5,-1.75)); poly([(-2.3,.25),(2.3,.25),(2.3,1.5),(-2.3,1.5)],s,paper('wall',(.78,.42,.16),trans=.3,crinkle=.1),0,.015,[rect(-1.9,.6,-1.3,1.15),rect(-.95,.6,-.35,1.15),rect(.95,.6,1.55,1.15),rect(.05,.26,.6,1.2)]); poly([(-2.75,1.42),(2.75,1.42),(2.1,2.25),(-2.1,2.25)],s,d,-.05); poly(rect(-2.4,.12,2.4,.27),s,d,-.04)
    bell=pc((2.75,.0,-.2),s,.02); poly(rect(-.03,0,.03,1.9),bell,d); poly(rect(-.03,1.8,.42,1.86),bell,d); b2=pc((.33,-.01,1.8),bell,.12); poly([(-.13,-.32),(.13,-.32),(.08,-.05),(-.08,-.05)],b2,d)
    K=[person(-1.9+i*.52,-1.98,.78,d,None,skirt=i%2,y=.9,ph=i) for i in range(6)]; T=person(1.65,-1.98,1.12,d,None,skirt=1,y=.9,hat=1); far=person(-4.0,-1.55,.62,d,None,hat=1,y=1.95)
    F=[(-2.2,2.45),(-1.2,2.72),(-.1,2.5),(.9,2.8),(1.9,2.35)]; hs=[heli2((x,4.9,z),.30) for x,z in F]
    def P(f,q,M):
        g=cl((f-44)/36)
        for i,k in enumerate(K): M(k,(min(f,46)*.018,0,.05*abs(math.sin(f*.55+i*.9))*(1 if f<46 else 0)))
        M(T,(min(f,46)*.012,0,0)); M(far,(-f*.006,0,0))
        for i,h in enumerate(hs): w=ease((g-.04*i)*1.2); h.scale=(.02+2.3*w,)*3; M(h,((F[i][0]+.1)*.55*w,-1.2*w,-1.7*(1-ease(g*1.6))+.05*math.sin(f*.5+i)))
        setcol(sk,mixc([(1,.93,.74),(1,.55,.20)],g)); PIECES_SWAY[0]=1+3*g; return lerp(1,.8,g)
    POSE=P
PIECES_SWAY=[1]
def shot_end():
    global POSE,TOTAL,LTS; TOTAL=130; reset(); E=cave(True); sky(burn=True); S=sunp((1.3,4.94,1.55),1.75,None,True); tm=paper('tmp',(.62,.10,.03),crinkle=.1,burn=((.6,4.09,-.6),-3,2.6)); T=temple2((1.3,4.09,-1.45),1,None,tm); Rv=riverV(None,.42); B,_=patrol((-.05,.30,-2.35),.62,2); R_,LTS=rig(); hv=light('POINT',(.6,-1.2,-.6),0,(1,.32,.07),.8); SP=sparkle(260,((-7,7),(-1.5,3),(-4,5)))
    bn=[(m,[n for n in m.node_tree.nodes if n.name=='BURN'][0]) for m in bpy.data.materials if m.use_nodes and 'BURN' in m.node_tree.nodes]; o={'sky':6.4,'sunC':5.6,'tmp':5.0}
    def P(f,q,M):
        g=cl((f-12)/96)
        for m,n in bn: k=o.get(m.name) if m.name in o else float(m.name[1:]); n.inputs[1].default_value=1.3-3.2+(g**1.25)*15.5-(6.4-k)*.55*1.0*g-.0
        hv.data.energy=(420*math.sin(math.pi*cl(g*1.02))+45*g)*q.uniform(.75,1.2); SP.location=(q.uniform(-.5,.5),q.uniform(-.2,.2),((f*.31)%2.5)-1.2); SP.hide_render=not(.05<g<.97)
        w=ease((f-30)/95); B.scale=(1+.45*w,)*3; M(B,(lerp(0,.98,w),0,lerp(0,-.36,w)+.025*math.sin(f*.5))); return lerp(1,.75,g)
    POSE=P
SW=[.32]
def raw(loc=(0,0,0),par=None): e=empty(loc); e.parent=par; return e
def waves(y,z,am,per,m,par=None,x0=-22,x1=22):
    e=pc((0,y,z),par); n=int((x1-x0)/per*8); poly([(x0+(x1-x0)*j/n,am*abs(math.sin(math.pi*(x0+(x1-x0)*j/n)/per))**.8) for j in range(n+1)]+[(x1,-6),(x0,-6)],e,m,0,.012); return e
def hills(y,b,am,m,seed=0,par=None): e=pc((0,y,0),par); poly([(-20+j*.25,b+am*(math.sin((j*.25)*.7+seed)+.5*math.sin((j*.25)*1.5+seed*2))) for j in range(161)]+[(20,-9),(-20,-9)],e,m,0,.02); return e
def frame(m,ph=.4,y=-.6): H,f,cx=hole(0,random.Random(9),ph,.9); e=pc((0,y,0)); poly([(-14,-9),(14,-9),(14,10),(-14,10)],e,m,0,.02,[[(x*.93,z*.95+.1) for x,z in H]]); return e
ring=lambda x,z,r,w=.03:(disc(x,z,r,28),[disc(x,z,r-w,28)])
def hide(e,on): e.scale=(.0001 if on else 1,)*3
def stick(par,m,w=.02): e=raw((0,0,0),par); poly(rect(0,-w/2,1,w/2),e,m,0,.004); return e
def aim(e,a,b,y): dx,dz=b[0]-a[0],b[1]-a[1]; e.location=(a[0],y,a[1]); e.scale.x=math.hypot(dx,dz); e.rotation_euler.y=-math.atan2(dz,dx)
def shot_fan():
    global POSE,TOTAL,LTS; TOTAL=90; reset(); rg,LTS=rig(tgt=(0,2,.3)); sky((.99,.60,.24),.35); sunp((1.5,5.2,.6),2.0,None,col=(1,.17,.01)); hills(3.7,-1.5,.25,mat(4),1); hills(3.0,-2.0,.25,mat(3),3)
    for x,z,h in((-4.6,-1.9,3.3),(-2.0,-2.0,2.6),(3.6,-1.9,3.1),(6.2,-2.0,3.4)): palm2(x,z,h,mat(3),None,3.06,.3,.08,x)
    wl=paper('wl',(.66,.22,.075),trans=.12,crinkle=.14); I=ink(); WL=[]
    for sg in(-1,1):
        e=pc((0,1.7+(.05 if sg<0 else 0),0)); o=.10 if sg<0 else 0; WL.append(e); q=[(o,9),(sg*16,9),(sg*16,-9),(o,-9),(o,-.55),(sg*2.5,-.55),(sg*2.5,2.0),(o,2.0)]; poly(q if sg<0 else q[::-1],e,wl); 
        poly(rect(*sorted((sg*2.42,sg*2.62))[:1],-.7,max(sg*2.42,sg*2.62),2.15),e,I,-.04); poly(rect(min(0,sg*2.62),2.0,max(0,sg*2.62),2.15),e,I,-.04); poly(rect(min(0,sg*2.62),-.7,max(0,sg*2.62),-.55),e,I,-.04)
        for i in range(8): z=-.42+i*.31; poly(rect(min(0,sg*2.45),z,max(0,sg*2.45),z+.085),e,wl,-.02,.006)
    bd=pc((0,.4,-2.75)); poly([(-3.6,-.9),(-3.6,1.35),(-3.4,1.35),(-3.4,.42),(3.2,.42),(3.2,.85),(3.4,.85),(3.4,-.9),(3.2,-.9),(3.2,-.05),(-3.4,-.05),(-3.4,-.9)],bd,I); poly([(-3.3,.42),(-3.2,.66),(-2.1,.62),(-2.0,.42)],bd,paper('pil',(.88,.70,.46),trans=.2,crinkle=.15),.02)
    mn=pc((0,-.06,0),bd,.0); poly(disc(-2.5,.78,.21,24),mn,I); poly([(-2.3,.42),(-2.3,.78),(-1.6,.92),(-.6,.80),(.3,.72),(1.0,1.18),(1.25,1.12),(1.7,.55),(2.5,.60),(2.55,.78),(2.68,.76),(2.68,.42)],mn,I); arm=raw((-1.5,-.02,.80),mn); poly([(0,.05),(.9,-.02),(.95,-.12),(0,-.09)],arm,I)
    tb=pc((4.6,.45,-3.0)); poly([(-.8,.9),(.8,.9),(.8,.75),(.55,.75),(.55,-1),(.4,-1),(.4,.75),(-.4,.75),(-.4,-1),(-.55,-1),(-.55,.75),(-.8,.75)],tb,I); poly([(-.35,.9),(-.05,.9),(-.05,1.45),(-.14,1.6),(-.14,1.85),(-.26,1.85),(-.26,1.6),(-.35,1.45)],tb,paper('btl',(.60,.22,.03),trans=.6,crinkle=.05,emit=.15)); poly([(.2,.9),(.5,.9),(.54,1.2),(.16,1.2)],tb,paper('gls',(.95,.62,.24),trans=.6,crinkle=.05,emit=.15))
    s=2.15; X,Z=0,2.62; h=heli2((X+.09*s,.15,Z-.355*s),s,None,I); hr=HEL[-1][1]; rod=pc((X,.17,Z)); poly(rect(-.035,0,.035,8),rod,I); poly([(-.22,-.10),(.22,-.10),(.30,.10),(-.30,.10)],rod,I,-.02); fb=raw((X,.13,Z)); poly([(-2.15,-.045),(-.2,-.02),(.2,-.02),(2.15,-.045),(2.15,.045),(.2,.03),(-.2,.03),(-2.15,.045)],fb,I)
    def P(f,q,M):
        a=.16*f+.012*max(0,f-14)**2*.9; fb.scale.x=max(.06,abs(math.cos(a))); w=ease((f-36)/14)
        for sg,e in zip((-1,1),WL): M(e,(sg*11*w,0,0))
        M(bd,(0,0,-4.5*ease((f-40)/12))); M(tb,(3*w,0,-4*w)); M(rod,(0,0,7*ease((f-50)/9))); d=back((f-46)/13); up=ease((f-68)/27)
        off=(-10.5*up,-.6*up,.35*math.sin(up*3)); M(h,(off[0],off[1],off[2]-(1-d)*6)); dk=f>=59; hide(fb,dk) if dk else None; hide(hr,not dk); arm.rotation_euler.y=.05*math.sin(f*.3)
        return lerp(1.15,1,w)
    POSE=P
def shot_book():
    global POSE,TOTAL,LTS; TOTAL=110; reset(); rg,LTS=rig(tgt=(0,2,.25),n=5); cam=bpy.context.scene.camera; cam.data.dof.use_dof=False; c0=cam.location.copy()
    I=ink(); B=pc((0,0,0)); pg=paper('pg',(.95,.80,.56),trans=.25,crinkle=.12); pg2=paper('pg2',(.78,.60,.36),trans=.2,crinkle=.12)
    hx,hz=1.85,.62; hw,hh=1.52,.98
    for i in range(3): poly(rect(0,-2.4-.03*i,3.7+.05*i,2.45-.02*i),B,pg2 if i else pg,.03*i,.006,[rect(hx-hw,hz-hh,hx+hw,hz+hh)])
    poly(rect(-.12,-2.62,3.9,2.62),B,paper('cvb',(.10,.022,.020),trans=.03,crinkle=.15),.12,.02,[rect(hx-hw,hz-hh,hx+hw,hz+hh)])
    poly(rect(-30,-14,30,14),B,paper('dsk',(.50,.12,.035),trans=.15,crinkle=.15,scale=3),.24,.01,[rect(hx-hw,hz-hh,hx+hw,hz+hh)])
    for i,w in enumerate((2.6,2.8,2.4,2.75,1.7)): poly(rect(hx-1.4,-.80-i*.27,hx-1.4+w,-.75-i*.27),B,paper('ln',(.30,.15,.08),trans=0,crinkle=.05),-.012,.003)
    cv=raw((0,-.07,0),B); poly(rect(-.12,-2.62,3.9,2.62),cv,lib.M['cvb'],0,.025); poly(rect(.15,-2.35,3.65,2.35),cv,paper('cvr',(.42,.050,.022),trans=.05,crinkle=.14),-.035,.008); cr=paper('ct',(1,.86,.58),trans=.15,crinkle=.1,emit=.12)
    poly(disc(1.9,-.55,1.05,60),cv,paper('cs',(1,.26,.02),trans=.2,crinkle=.1,emit=.12),-.05,.008); poly([(.45,-1.15),(3.35,-1.15),(3.35,-2.1),(.45,-2.1)],cv,I,-.062,.006); poly([(.95,-1.0),(2.7,-1.0),(2.95,-.72),(.75,-.72)],cv,I,-.075,.006); poly(rect(1.2,-.72,2.3,-.45),cv,I,-.075,.006); poly(rect(1.5,-.45,1.68,.1),cv,I,-.075,.006)
    text('黑暗之心',(1.9,-.07,1.55),.68,cr,cv,.012); text('HEART OF DARKNESS',(1.9,-.07,.98),.235,cr,cv,.01); text('Joseph Conrad',(1.9,-.07,-1.85),.22,cr,cv,.01)
    back_=poly(rect(-.12,-2.62,3.9,2.62),cv,pg2,.03,.004)
    D=raw((hx,.35,hz),B); D.scale=(.36,)*3; sk=paper('sky',(1,.86,.56),trans=.6,crinkle=.1,emit=.45); box((0,7.0,0),(26,.04,16),sk,D); sunp((1.5,6.2,1.4),1.7,D); LY=[hills(5.0,-.8,.35,mat(5),1,D),hills(4.0,-1.2,.32,mat(4),3,D),hills(3.0,-1.6,.25,mat(3),5,D)]
    r=random.Random(5)
    for x in(-6.4,-5.1,-3.7,3.6,5.0,6.3): palm2(x,-1.9,r.uniform(2.7,3.7),mat(2 if abs(x)>4 else 3),D,2.5 if abs(x)>4 else 2.9,r.uniform(-.4,.4),.09,x)
    W=[waves(1.8,-1.85,.10,.9,paper('w0',(.98,.72,.34),trans=.4,crinkle=.1,emit=.15),D),waves(.7,-2.5,.15,1.3,paper('w2',(.70,.30,.09),trans=.3,crinkle=.1),D)]
    F1=raw((0,1.2,-2.0),D); st=pc((0,0,0),F1,.02); poly([(-2.0,.35),(1.9,.35),(1.7,-.25),(-1.7,-.25)],st,I); poly(rect(-1.1,.35,1.3,.85),st,I,0,.012,[rect(-.9+i*.45,.48,-.65+i*.45,.72) for i in range(5)]); poly(rect(-1.35,.85,1.55,.93),st,I); poly(rect(-.55,.93,.35,1.25),st,I); poly([(-.95,.93),(-.70,.93),(-.72,2.1),(-.93,2.1)],st,I)
    wh=raw((1.75,-.05,.15),st); a,b=ring(0,0,.52,.09); poly(a,wh,I,0,.01,b); [poly([(math.cos(t)*.0-math.sin(t)*.03,math.cos(t)*.03),(math.cos(t)*.5-math.sin(t)*.03,math.sin(t)*.5+math.cos(t)*.03),(math.cos(t)*.5+math.sin(t)*.03,math.sin(t)*.5-math.cos(t)*.03),(math.sin(t)*.03,-math.cos(t)*.03)],wh,I) for t in [math.pi*i/4 for i in range(8)]]
    smk=paper('smk',(.55,.30,.16),trans=.4,crinkle=.15); SM=[]
    for i in range(6): e=raw((0,.05,0),st); poly([(math.cos(t)*(.3+.05*math.sin(5*t)),math.sin(t)*(.24+.05*math.sin(5*t+1))) for t in [2*math.pi*j/40 for j in range(40)]],e,smk,.01*i,.006); SM.append(e)
    F2=raw((0,1.2,-2.0),D); patrol((0,0,0),1.35,5,F2)
    def P(f,q,M):
        o=ease((f-9)/21); cv.rotation_euler.z=-math.radians(176)*o; M(B,(lerp(-1.9,0,o),0,0)); g=ease((f-30)/26)
        # hinge swings toward the viewer, then the camera walks into the window cut in the page
        t=V((hx,-3.05,hz)); cam.location=c0.lerp(t,g); tg=V((0,2,.25)).lerp(V((hx,2,hz)),g); cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler()
        fl=cl((f-70)/10); F1.scale.x=max(.0001,math.cos(fl*math.pi)) if fl<.5 else .0001; F2.scale.x=max(.0001,-math.cos(fl*math.pi)) if fl>=.5 else .0001
        if fl>=.5: F1.scale=(.0001,)*3
        wh.rotation_euler.y=-f*.28
        for i,e in enumerate(SM): u=((f*.045+i/6)%1); e.location=(-.82+1.9*u,.05,2.15+1.5*u); e.scale=(.35+1.5*u,1,.35+1.5*u)
        for j,e in enumerate(W): M(e,([.5,-.6][j]*math.sin(f*.2+j),0,.04*math.sin(f*.4+j)))
        u=ease((f-68)/20); setcol(sk,mixc([(1,.86,.56),(.98,.42,.13)],u)); return 1
    POSE=P
def tongues(par,m,n,w,h,seed=0,lean=0,y=0):
    r=random.Random(seed)
    for i in range(n):
        u=(i+.5)/n*2-1; x=u*w*.55; a=u*.75+lean+r.uniform(-.1,.1); H=h*(1-.45*u*u)*r.uniform(.8,1.15); W=.13*h*r.uniform(.8,1.2); L=[];R=[]
        for j in range(15): t=j/14; b=a+(.9*u+lean*.8)*t*t; cx=x+math.sin(b)*H*t; cz=math.cos(b)*H*t-.35*H*abs(u)*t*t; ww=W*(1-t)**.65*(.75+.5*math.sin(3*t)); L.append((cx-ww,cz)); R.append((cx+ww,cz))
        e=L[-1]; poly(L+R[::-1],par,m,y+.006*i,.005); poly(disc(e[0]+.09*u*h,e[1]+.05*h,.035*h,12),par,m,y,.005); poly(disc(e[0]+.17*u*h+.02,e[1]-.02*h,.022*h,10),par,m,y,.005)
    poly([(-w*.8+1.6*w*j/40,.16*h*math.sin(math.pi*j/40)**.6) for j in range(41)]+[(w*.8,-.1*h),(-w*.8,-.1*h)],par,m,y-.01,.005)
def bicycle(par,m,x,z,s):
    P=lambda q:[(x+a*s,z+b*s) for a,b in q]
    for c in(-.5,.5): a,b=ring(x+c*s,z,.32*s,.045*s); poly(a,par,m,0,.006,b)
    for a,b in(((-.5,0),(-.15,.42)),((-.15,.42),(.35,.42)),((.35,.42),(.5,0)),((-.15,.42),(.02,0)),((.02,0),(.35,.42)),((-.5,0),(.02,0)),((.35,.42),(.32,.6)),((.32,.6),(.18,.62)),((-.15,.42),(-.18,.52)),((-.28,.53),(-.08,.53))):
        dx,dz=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dz); nx,nz=-dz/L*.022,dx/L*.022; poly(P([(a[0]+nx,a[1]+nz),(b[0]+nx,b[1]+nz),(b[0]-nx,b[1]-nz),(a[0]-nx,a[1]-nz)]),par,m,0,.006)
def shot_ski():
    global POSE,TOTAL,LTS; TOTAL=85; reset(); rg,LTS=rig(tgt=(0,2,.3)); sky((1,.88,.60),.42); sunp((-2.6,5.2,2.0),1.15); frame(ink(),1.2); hills(4.6,-.55,.25,mat(5),2); HL=[]
    for y,b,k,sp in((3.9,-.85,4,.05),(3.2,-1.15,3,.09)):
        e=hills(y,b,.2,mat(k),k); HL.append((e,sp)); r=random.Random(k); [palm2(-9+i*1.55+r.uniform(-.5,.5),b-.1,r.uniform(1.5,2.4),mat(k),e,-.04,r.uniform(-.4,.4),.07,i) for i in range(19)]
    wc=[(1,.80,.44),(.96,.62,.24),(.82,.42,.13),(.62,.25,.07)]; wm=[paper(f'w{i}',c,trans=.4,crinkle=.1,emit=.10 if i<2 else 0) for i,c in enumerate(wc)]; WV=[waves(2.6,-1.25,.10,.9,wm[0]),waves(1.7,-1.75,.15,1.2,wm[1]),waves(.75,-2.3,.17,1.5,wm[2]),waves(-.25,-2.95,.18,1.8,wm[3])]
    I=ink(); B,C=patrol((-2.4,1.2,-1.65),1.15,5); wh=paper('spy',(1,.95,.82),trans=.4,crinkle=.08,emit=.55)
    for x in(-1.3,-.85): person(x,.36,.66,I,B,y=-.03,arms=1,ph=x*5)
    wk=pc((-.75,1.15,-1.72)); tongues(wk,wh,5,.7,.55,4,.35)
    S=pc((3.4,1.15,-1.45),None,.05); poly([(.02,0),(.16,.02),(.10,.42),(.30,.72),(.52,1.18),(.40,1.26),(.12,.86),(-.10,.46)],S,I); poly(disc(.50,1.42,.135,22),S,I); poly([(.42,1.2),(.40,1.08),(-.42,1.02),(-.44,1.10)],S,I,-.01); poly([(-.55,.10),(.55,-.06),(.55,-.01),(-.50,.16),(-.62,.20)],S,I)
    fan=raw((.35,.03,0),S); tongues(fan,wh,6,.7,1.15,5,.75); rp=stick(None,I,.022)
    sm=paper('smp',(.10,.035,.022),trans=.1,crinkle=.1); s=pc((0,.25,-2.2)); poly([(-1.55,.38),(-1.05,.16),(1.05,.16),(1.55,.40),(1.1,-.15),(-1.1,-.15)],s,sm); person(-.95,.16,.80,sm,s,hat=1,y=.02); person(1.0,.16,.72,sm,s,hat=1,y=.02,ph=2); bicycle(s,sm,.05,.48,.95)
    sp=raw((0,.05,-2.3)); tongues(sp,wh,9,1.5,1.75,6); dr=raw((0,.04,-2.0)); r=random.Random(3); [poly([(x,z-.10),(x+.05,z),(x,z+.07),(x-.05,z)],dr,wh,0,.005) for x,z in [(r.uniform(-1.7,1.7),r.uniform(.5,2.2)) for _ in range(34)]]
    def P(f,q,M):
        for e,v in HL: M(e,(min(f*v,8)-4,0,0))
        for j,e in enumerate(WV): M(e,((f*(.16+.04*j))%[.9,1.2,1.5,1.8][j],0,.03*math.sin(f*.5+j)))
        bx,bz=.12*math.sin(f*.2),.07*math.sin(f*.7); M(B,(bx,0,bz)); M(wk,(bx,0,bz)); wk.scale.z=q.uniform(.7,1.25)
        sx,sz=.75*math.sin(f*.13),.14*abs(math.sin(f*.35)); M(S,(sx,0,sz)); fan.scale=(q.uniform(.85,1.15),1,q.uniform(.7,1.2)); aim(rp,(-2.4+bx+1.05*1.15,-1.65+bz+.45),(3.4+sx-.43,-1.45+sz+1.06),1.13)
        x=-8.6+.205*f; hit=cl((f-50)/18); rock=math.sin(hit*math.pi)*.32*math.sin(f*1.1)+.0; s.rotation_euler.y=rock; s['b0']=rock; M(s,(x,0,.06*math.sin(f*.5)+.20*math.sin(hit*math.pi)))
        a=math.sin(math.pi*cl((f-50)/12)); sp.location.x=x+.2; sp.scale=(.6+.5*a,1,max(.0001,a*q.uniform(.9,1.1))); b=cl((f-52)/14); dr.location=(x+.2,.04,-2.4+1.6*math.sin(math.pi*b)); dr.scale=(.5+.8*b,)*3 if 0<b<1 else (.0001,)*3
        return 1
    POSE=P
def jet(loc,s):
    e=pc(loc,None,.02,loc[0]); m=ink(); P=lambda q:[(x*s,z*s) for x,z in q]; poly(P([(-1.25,-.02),(-.75,.07),(-.5,.17),(-.2,.16),(-.05,.09),(.6,.10),(.92,.42),(1.08,.42),(1.0,.08),(1.12,.05),(1.10,-.05),(-.6,-.09)]),e,m); poly(P([(-.15,-.02),(.45,-.02),(.80,-.22),(.62,-.22)]),e,m,-.03); return e
def shot_napalm():
    global POSE,TOTAL,LTS; TOTAL=90; reset(); rg,LTS=rig(tgt=(0,2,.35)); sk=sky((1,.86,.56),.38); S=sunp((-2.7,5.3,2.3),.95); frame(ink(),2.4); r=random.Random(12); hills(4.6,-.7,.25,mat(5),3); FX=[(4.9-i*1.42) for i in range(8)]; FR=[]
    for i,x in enumerate(FX):
        for y,z,h,dx in((3.65,-1.25,3.3,0),(2.45,-1.65,2.5,.55)): e=raw((x+dx,y,z)); flames(0,-.2,h,e,3,0,i*3+int(y),.52); FR.append((e,i+(.8 if y<3 else 0)))
    for y,b,k,n in((3.1,-1.15,3,17),(1.9,-1.6,2,13)):
        e=hills(y,b,.16,mat(k),k+4); [palm2(-8.5+i*17/n+r.uniform(-.4,.4),b-.1,r.uniform(1.9,3.0),mat(k),e,-.04,r.uniform(-.5,.5),.085,i) for i in range(n)]
    hills(.7,-2.35,.10,mat(1),9); I=ink(); dk=paper('smk',(.10,.035,.028),trans=.1,crinkle=.16); SM=[]
    for i in range(14): e=raw((0,4.1+.03*i,0)); poly([(math.cos(t)*(1+.12*math.sin(6*t+i)),math.sin(t)*(.85+.12*math.sin(5*t+i))) for t in [2*math.pi*j/60 for j in range(60)]],e,dk,0,.01); SM.append((e,r.uniform(-5.5,5.0),r.uniform(.8,1.5),r.random()))
    K=pc((-2.3,.1,-2.75),None,.012); h=2.75; person(0,0,h,I,K); poly([(-.27*h,.945*h),(.27*h,.955*h),(.24*h,.915*h),(-.24*h,.905*h)],K,I,-.02); poly([(-.115*h,.94*h),(.115*h,.94*h),(.10*h,1.09*h),(0,1.065*h),(-.10*h,1.09*h)],K,I,-.02); poly([(-.10*h,.765*h),(.10*h,.765*h),(0,.63*h)],K,paper('scf',(.95,.58,.12),trans=.3,crinkle=.1,emit=.1),-.04)
    for sg in(-1,1): poly([(sg*.11*h,.75*h),(sg*.24*h,.56*h),(sg*.10*h,.43*h),(sg*.09*h,.48*h),(sg*.175*h,.565*h),(sg*.08*h,.68*h)],K,I,-.02)
    CR=[]
    for i,x in enumerate((.2,1.7,3.3)):
        e=pc((x,.12,-2.75),None,.015,i); CR.append(e); q=1.35; poly([(-.35*q,0),(.30*q,0),(.34*q,.12*q),(.12*q,.20*q),(.22*q,.50*q),(.02*q,.66*q),(-.20*q,.58*q),(-.22*q,.30*q),(-.38*q,.18*q)],e,I); poly(disc(-.14*q,.72*q,.12*q,20),e,I); poly([(-.31*q,.73*q),(.03*q,.73*q),(0,.86*q),(-.14*q,.91*q),(-.28*q,.86*q)],e,I,-.02)
    J=[jet((9,3.4,2.75),1.0),jet((10.8,3.9,3.25),.75)]
    def P(f,q,M):
        for i,j in enumerate(J): M(j,(-.92*max(0,f-4-i*2),0,-.05*math.sin(f*.4+i)))
        for e,i in FR: t=(f-20-i*2.3); g=back(t/7) if t>0 else 0; e.scale=(max(.0001,min(1,g*1.2)),1,max(.0001,g*(1.12 if t<12 else 1)*lerp(1,.72,cl((f-62)/28))))
        u=cl((f-22)/30); setcol(sk,mixc([(1,.86,.56),(1,.46,.10),(.80,.20,.05)],u*1.0+cl((f-60)/30))); 
        for e,x,sz,p in SM: t=cl((f-34-p*22)/34); e.location=(x+1.2*t,e.location.y,-1.2+4.4*t); e.scale=(max(.0001,sz*(.25+1.0*t)) if t>0 else .0001,1,max(.0001,sz*(.25+1.0*t)) if t>0 else .0001)
        for i,e in enumerate(CR): k=ease((f-20)/5); M(e,(0,0,-.22*k))
        return lerp(1,.8,u)+(.25*q.random() if 20<f<45 else 0)
    POSE=P
def shot_puppet():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3)); sky((1,.80,.48),.36,5.2); I=ink(); r=random.Random(2); cu=mat(2); 
    for sg in(-1,1):
        for i in range(4): e=pc((sg*(6.4-.55*i),.2+.25*i,0),None,.006,i); poly([(-1.1,8),(1.1,8),(1.0+.1*math.sin(i),1),(.8,-1),(1.15,-8),(-1.15,-8)],e,mat(1 if i%2 else 2))
    val=pc((0,.05,3.25)); poly([(-9+18*j/160,-.35-.55*abs(math.sin(math.pi*(-9+18*j/160)/1.8))**.7) for j in range(161)]+[(9,6),(-9,6)],val,mat(1)); fl=pc((0,.9,-2.35)); poly([(-9,0),(9,0),(9,-5),(-9,-5)],fl,mat(1)); sp=paper('spot',(1,.92,.70),trans=.6,crinkle=.08,emit=.25)
    for x in(-2.3,2.3): poly(disc(x,.0,1.95,60),pc((0,4.6,.15)),sp)
    PU=[]
    for x in(-2.3,2.3):
        bar=pc((x,1.3,2.35),None,.03,x); poly(rect(-.95,-.05,.95,.05),bar,I); poly(rect(-.06,-.25,.06,.4),bar,I); poly(rect(-.012,.3,.012,6),bar,I,.02,.004); body=raw((x,1.3,2.35)); st=raw((0,.02,0),body); h=2.7; z0=-4.45
        for a,b in((-.80,-2.05),(.80,-2.05),(0,z0+.95*h)): poly(rect(a-.009,b,a+.009,0),st,I,0,.003)
        d=raw((0,0,z0+.8*h),body); Z=lambda q:[(a*h,(b-.8)*h) for a,b in q]
        poly(Z([(-.12,.78),(.12,.78),(.10,.42),(-.10,.42)]),d,I); poly([(a,b) for a,b in disc(0,.09*h,.105*h,28)],d,I); lim=[]
        for sg in(-1,1):
            L=raw((sg*.055*h,.01,-.38*h),d); poly([(-.045*h,.02*h),(.045*h,.02*h),(.035*h,-.38*h),(sg*.09*h,-.42*h),(-.035*h,-.42*h)] if sg>0 else [(-.045*h,.02*h),(.045*h,.02*h),(.035*h,-.42*h),(-.09*h,-.42*h),(-.035*h,-.38*h)],L,I); A=raw((sg*.11*h,.01,-.05*h),d); poly([(0,.03*h),(sg*.19*h,.115*h),(sg*.20*h,.075*h),(0,-.03*h)],A,I); lim.append((L,A,sg))
        PU.append((bar,body,st,d,lim))
    d=PU[0][3]; h=2.7; poly([(-.28*h,.155*h),(.28*h,.165*h),(.25*h,.125*h),(-.25*h,.115*h)],d,I,-.02); poly([(-.12*h,.15*h),(.12*h,.15*h),(.10*h,.30*h),(0,.275*h),(-.10*h,.30*h)],d,I,-.02)
    gs=paper('gst',(1,.66,.12),trans=.3,emit=.45,crinkle=.1); md=raw((-2.3,1.1,0)); poly([(-.13,.62),(.13,.62),(.09,.22),(-.09,.22)],md,paper('rb',(.85,.12,.03),trans=.3,crinkle=.1,emit=.15)); poly([(math.cos(math.pi/2+math.pi*i/5)*(.34 if i%2==0 else .14),math.sin(math.pi/2+math.pi*i/5)*(.34 if i%2==0 else .14)) for i in range(10)],md,gs,-.03)
    tg=raw((2.3,1.05,0)); rd=paper('trd',(.88,.07,.02),trans=.3,crinkle=.1,emit=.25)
    for i,(rr,m) in enumerate(((.78,rd),(.58,sp),(.38,rd),(.16,sp))): poly(disc(0,0,rr,48),tg,m,-.03*i,.01) if 0 else None
    for i,(ro,ri) in enumerate(((.80,.66),(.46,.34),(.10,0))): poly(disc(0,0,ro,48),tg,rd,-.02*i,.01,[disc(0,0,ri,48)] if ri else ())
    for a in range(4): c_,s_=[(1,0),(0,1),(-1,0),(0,-1)][a]; poly([(c_*.55-s_*.03,s_*.55+c_*.03),(c_*1.0-s_*.03,s_*1.0+c_*.03),(c_*1.0+s_*.03,s_*1.0-c_*.03),(c_*.55+s_*.03,s_*.55-c_*.03)],tg,rd,-.05,.01)
    cr=paper('sgn',(1,.88,.62),trans=.2,crinkle=.12,emit=.25); [(lambda e:(poly([(-.95,-.33),(.95,-.35),(.97,.34),(-.96,.33)],e,cr,.03),text(t,(0,0,0),.52,ink(),e)))(pc((x,.55,-2.52),None,.01,x)) for x,t in((-2.3,'基爾戈'),(2.3,'寇茲'))]
    def P(f,q,M):
        for i,(bar,body,st,d,lim) in enumerate(PU):
            t=back((f-3-5*i)/12); x=[-2.3,2.3][i]; dz=(1-t)*6.5; cut=f>=66 and i==1; sw=.05*math.sin(f*.33+i*2); g=cl((f-66)/7) if i else 0; bz=dz+.06*math.sin(f*.35+i); M(bar,(0,0,bz+(2.8*ease((f-72)/10) if i else 0))); body.location=(x,1.3,2.35+bz); body.rotation_euler.y=sw*(1-g)
            hide(st,cut); fall=1-(1-min(1,g*g*1.0)); d.location.z=-4.45+.8*2.7-1.95*fall; d.rotation_euler.y=1.25*ease(cl((f-68)/6)) if i else 0
            for L,A,sg in lim: L.rotation_euler.y=.10*math.sin(f*.42+sg)*(1-g)+(sg*.5*g); A.rotation_euler.y=.06*math.sin(f*.5+sg)*(1-g)+sg*1.0*g
        t=back((f-24)/9); md.location=(-2.3+.05*math.sin(f*.33),1.1,lerp(5,-.60,t)); a=back((f-46)/8); tg.location=(2.3+.05*math.sin(f*.33+2),1.05,-.40); hide(tg,f<46); 
        if f>=46: tg.scale=(lerp(3.2,1,ease((f-46)/7)),)*3; 
        if f>=66: hide(tg,True)
        return 1
    POSE=P
def templebg(I,crowd=True):
    sk=sky((.80,.12,.035),.32); sunp((2.9,5.2,1.5),1.35,None,col=(1,.34,.02)); hills(4.6,-.9,.3,mat(2),1); cm=paper('cmp',(.50,.060,.024),trans=.35,crinkle=.12); return sk,cm
def shot_rise():
    global POSE,TOTAL,LTS; TOTAL=90; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk,cm=templebg(I); temple2((0,4.0,-1.6),2.0,None,cm); frame(I,3.0); r=random.Random(8)
    for x in(-3.9,3.9): e=pc((x,3.4,-2),None,0); poly(rect(-.06,0,.06,2.2),e,I); flames(0,2.15,1.0,e,1,-.03,int(x*3),.3)
    for sg in(-1,1): [palm2(sg*x,-2.0,h,mat(1),None,3.0-.4*i,-.4*sg,.1,x) for i,(x,h) in enumerate(((5.0,3.6),(6.2,4.4)))]
    wm=[paper(f'w{i}',c,trans=.35,crinkle=.1) for i,c in enumerate([(.62,.17,.045),(.46,.10,.03),(.30,.055,.022),(.16,.03,.018)])]; WV=[waves(2.8,-1.35,.08,.9,wm[0]),waves(2.0,-1.7,.10,1.2,wm[1]),waves(1.0,-2.1,.12,1.5,wm[2]),waves(.0,-2.75,.13,1.9,wm[3])]
    H=pc((0,1.45,-2.1)); sk2=paper('fce',(.085,.030,.022),trans=.08,crinkle=.16); L=[(-3.0,-3.2),(-2.75,-1.15),(-2.3,-.72),(-1.0,-.42),(-.62,-.22),(-.60,.15),(-.80,.42),(-.92,.95),(-.98,1.0),(-1.04,1.28),(-.96,1.52),(-.90,1.5),(-.86,2.0),(-.62,2.42),(-.25,2.60),(0,2.63)]; poly(L+[(-x,z) for x,z in L[::-1][1:]],H,sk2)
    st=paper('cam',(.20,.075,.032),trans=.1,crinkle=.12); [poly(q,H,st,-.03,.006) for q in([(-.84,1.86),(-.2,2.12),(-.12,1.98),(-.86,1.70)],[(.10,1.12),(.86,.92),(.80,.74),(.14,.98)],[(-.78,.72),(-.18,.62),(-.24,.46),(-.70,.52)],[(.25,2.36),(.66,2.1),(.76,1.92),(.2,2.2)])]
    poly([(-.10,1.42),(.10,1.42),(.17,.98),(0,.90),(-.17,.98)],H,st,-.035,.006); EY=[]
    for sg in(-1,1): e=raw((sg*.42,-.05,1.42),H); poly([(-.23,0),(-.1,.085),(.1,.085),(.23,0),(.1,-.07),(-.1,-.07)],e,glow('eye',(1,.62,.26),2.2)); poly(disc(0,.005,.07,18),e,I,-.02); EY.append(e)
    RP=[]
    for i in range(3): e=raw((0,1.35-.02*i,-2.1)); a=[(math.cos(t)*1,math.sin(t)*.10) for t in [2*math.pi*j/60 for j in range(60)]]; poly(a,e,paper('rip',(.95,.45,.14),trans=.4,crinkle=.05,emit=.15),0,.004,[[(x*.95,z*.72) for x,z in a]]); RP.append(e)
    def P(f,q,M):
        z=lerp(-3.4,-1.05,ease((f-12)/28))+1.12*ease((f-62)/22); M(H,(0,0,z+.03*math.sin(f*.3)))
        for j,e in enumerate(WV): M(e,([.25,-.3,.35,-.45][j]*math.sin(f*.17+j),0,.025*math.sin(f*.35+j)))
        op=0 if f<44 else (.15 if f in(56,57) else ease((f-44)/3)); 
        for e in EY: e.scale=(1,1,max(.0001,op))
        for i,e in enumerate(RP): u=((f*.03+i/3)%1); on=f>8; e.scale=((.8+2.6*u) if on else .0001,1,max(.0001,(1-u))*1.0 if on else .0001); e.location.z=-2.02
        return lerp(.75,1,cl(f/40))
    POSE=P
def shot_kneel():
    global POSE,TOTAL,LTS; TOTAL=105; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk,cm=templebg(I); tm=pc((0,3.6,-1.95)); 
    for i in range(7): w=4.7-i*.52; poly(rect(-w,i*.42,w,(i+1)*.42),tm,cm if i%2 else paper('cm2',(.40,.045,.02),trans=.3,crinkle=.12),.03*i)
    poly([(-1.0,2.94),(-1.0,4.2),(-.75,4.7),(0,5.1),(.75,4.7),(1.0,4.2),(1.0,2.94)],tm,cm,.25,.012,[[(-.42,2.94),(-.42,3.8),(0,4.1),(.42,3.8),(.42,2.94)]]); sm_=paper('str',(.74,.17,.05),trans=.3,crinkle=.12)
    for i in range(14): w=.72+.03*(14-i)*.5; poly(rect(-w,i*.21,w,i*.21+.15),tm,sm_,-.05,.006)
    frame(I,.9); hills(1.5,-2.35,.05,mat(1),4)
    for x in(-5.1,5.1): e=pc((x,1.9,-2.3),None,0); poly(rect(-.07,0,.07,2.5),e,I); flames(0,2.45,1.1,e,1,-.03,int(x*3),.3)
    CW=[]; r=random.Random(6)
    for row,(y,z,h,n) in enumerate(((2.9,-2.05,1.05,6),(2.2,-2.35,1.3,6),(1.0,-2.95,1.65,5))):
        for sg in(-1,1):
            for i in range(n):
                x=sg*(1.55+.12*row+i*(.62+.10*row)+r.uniform(-.06,.06)); a=person(x,z,h,I,None,y=y+.01*i,ph=r.uniform(0,6)); k=pc((x,y+.01*i,z),None,.012,i); s=h*sg; q=[(.26*s,0),(-.24*s,0),(-.30*s,.05*h),(-.20*s,.16*h),(-.05*s,.38*h),(.10*s,.44*h),(.24*s,.30*h),(.30*s,.10*h)]; poly(q,k,I); poly(disc(-.20*s,.30*h,.095*h,18),k,I); CW.append((a,k,34+row*7+i*1.6+r.uniform(0,2)))
    W=person(0,0,1.0,I,None,y=2.0); W.location=(0,2.0,1.0); PIECES[[p[0] for p in PIECES].index(W)][1]=V((0,2.0,1.0)); bl=raw((.17,-.03,.42),W); poly([(-.02,.06),(.03,.06),(.07,-.42),(-.03,-.48)],bl,paper('bld',(.95,.66,.34),trans=.1,crinkle=.05,emit=.15)); LN=person(0,-2.35,1.55,I,None,y=1.3,ph=3)
    drop=raw((0,1.85,0)); poly([(-.03,.10),(.04,.10),(.10,-.62),(-.05,-.70)],drop,lib.M['bld'])
    def P(f,q,M):
        w=ease((f-8)/52); stp=math.floor(w*13)/13 if w<1 else 1; z=lerp(0,-3.15,stp); sc=lerp(1,1.6,stp); g=ease((f-80)/24); W.scale=(sc*(1+.35*g),)*3; M(W,(-.0-.45*g,-.9*g,z-.75*g+.04*abs(math.sin(f*.6))*(1 if 8<f<60 or f>80 else 0)))
        for a,k,t0 in CW: dn=f>=t0; hide(a,dn); hide(k,not dn); b=cl((f-t0)/3); M(k,(0,0,(1-b)*.25*(1 if dn else 0)))
        d=cl((f-66)/6); hide(bl,f>=66); hide(drop,f<66); drop.location=(.30,1.85,lerp(-1.35,-2.27,d*d)); drop.rotation_euler.y=1.35*d if f>=66 else 0
        M(LN,(.95*1.0-.1*g+(1-ease((f-68)/12))*7.5,-.2*g,-.3*g+.04*abs(math.sin(f*.6+1)))); LN.scale=(1+.35*g,)*3
        return lerp(1,.85,g)
    POSE=P
def base_bg(loop):
    sky((1,.86,.56),.40); sunp((3.9,5.2,1.3),1.45); frame(ink(),1.2); hills(4.6,-1.1,.24,mat(5),2); hills(3.8,-1.5,.2,mat(4),5); r=random.Random(3)
    for sg in(-1,1): [palm2(sg*x,-2.0,h,mat(k),None,y,-.4*sg,.1,x) for x,h,k,y in((4.2,2.3,4,3.5),(5.4,3.3,3,2.9),(6.3,4.2,2,2.2))]
    return [waves(2.0,-1.9,.09,.8,paper('w0',(.98,.72,.34),trans=.4,crinkle=.1,emit=.12)),waves(1.2,-2.3,.12,1.0,paper('w1',(.90,.52,.18),trans=.4,crinkle=.1)),waves(.2,-2.95,.14,1.6,paper('w2',(.70,.30,.09),trans=.3,crinkle=.1))]
def shot_loop():
    global POSE,TOTAL,LTS; TOTAL=80; reset(); rg,LTS=rig(tgt=(0,2,.3)); W=base_bg(1); B,_=patrol((-2.2,.7,-2.4),.95,5); SW[0]=2*math.pi*4/80; w=2*math.pi/80
    def P(f,q,M):
        for j,e in enumerate(W): M(e,([.8,1.0,1.6][j]*[2,3,3][j]*f/80,0,.03*math.sin(f*w*5+j)))
        M(B,(.25*math.sin(f*w),0,.05*math.sin(f*w*6))); return 1
    POSE=P
def shot_sign():
    global POSE,TOTAL,LTS; TOTAL=45; reset(); rg,LTS=rig(tgt=(0,2,.3)); W=base_bg(0); cr=paper('sgn',(1,.88,.62),trans=.2,crinkle=.12,emit=.30); T=pc((0,-.2,.35),None,.010); poly([(-3.7,-.98),(3.65,-1.04),(3.75,1.0),(-3.65,1.04)],T,cr,0,.04); poly([(-3.52,-.82),(3.48,-.88),(3.57,.84),(-3.48,.88)],T,paper('sge',(.80,.13,.03),trans=.1,crinkle=.1),-.05,.004,[[(-3.45,-.75),(3.41,-.81),(3.50,.77),(-3.41,.81)]]); [poly(rect(x-.012,.9,x+.012,9),T,cr,.05,.004) for x in(-2.9,2.9)]
    def P(f,q,M):
        for j,e in enumerate(W): M(e,([.25,-.35,.5][j]*math.sin(f*.22+j),0,.03*math.sin(f*.4+j)))
        M(T,(0,0,(1-back((f-4)/12))*6)); return 1
    POSE=P
def shot_trans():
    global POSE,TOTAL,LTS; TOTAL=30; reset(); rg,LTS=rig(tgt=(0,2,.3)); bpy.context.scene.render.film_transparent=True; E=[]
    for i,k in enumerate((5,4,3,2,1)):
        e=pc((0,2.0-.45*i,0)); L=[(-11+.35*math.sin(j*.55+i)+.22*math.sin(j*1.3+i*2),-8+j*.4) for j in range(41)]; R=[(11+.35*math.sin(j*.6+i*3)+.22*math.sin(j*1.2+i),-8+j*.4) for j in range(41)]; poly(L+R[::-1],e,mat(k),0,.02); E.append(e)
    def P(f,q,M):
        for i,e in enumerate(E): a=ease((f-1-i*1.6)/7); b=ease((f-16-(4-i)*1.4)/7); M(e,(-21*(1-a)+21*b,0,0))
        return 1
    POSE=P
def star(r1,r0,x=0,z=0): return [(x+math.cos(math.pi/2+math.pi*i/5)*(r1 if i%2==0 else r0),z+math.sin(math.pi/2+math.pi*i/5)*(r1 if i%2==0 else r0)) for i in range(10)]
def huts(par,m,xs,y=0,z=0):
    for x,w in xs:
        h=pc((x,y,z),par); poly(rect(-w*.7,.35,w*.7,.95),h,m,0,.012,[rect(-.13,.36,.13,.78)]); poly([(-w,.9),(w,.9),(w*.45,1.5),(-w*.45,1.5)],h,m,-.03); [poly(rect(w*q-.03,-.6,w*q+.03,.4),h,m) for q in(-.6,-.2,.2,.6)]
def card(t,x,z,y,w,h,size,ph=0,strings=True,sub=None):
    cr=paper('sgn',(1,.88,.62),trans=.2,crinkle=.12,emit=.30); e=pc((x,y,z),None,.012,ph); poly([(-w,-h),(w,-h*1.06),(w*1.02,h),(-w*1.01,h*1.04)],e,cr,.03); [poly(rect(a-.01,h*.9,a+.01,9),e,cr,.05,.003) for a in(-w*.75,w*.75) if strings]
    if t: text(t,(0,0,h*.28 if sub else 0),size,ink(),e)
    if sub: text(sub,(0,0,-h*.45),size*.5,ink(),e)
    return e
def shot_apoc():
    global POSE,TOTAL,LTS; TOTAL=80; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sky((.86,.12,.03),.32); sunp((.3,5.2,1.6),1.5,None,col=(1,.40,.03)); hills(4.4,-.9,.3,mat(2),1); s=pc((0,2.6,-1.7)); huts(s,I,((-3.4,.9),(-1.2,1.05),(1.6,.95),(3.6,.85))); [flames(x,-.3,h,s,3,.2 if i%2 else -.1,i,.42) for i,(x,h) in enumerate(((-4.6,1.5),(-2.4,2.1),(.3,1.7),(2.6,2.3),(4.9,1.6)))]; hills(1.7,-2.0,.12,mat(1),5)
    [person(-3+i*1.5,-2.25,.95,I,None,skirt=i%2,hat=i%2,y=1.5,ph=i) for i in range(5)]
    r=random.Random(4); rip=[(r.uniform(-.16,.16)+.12*math.sin(j*.9),-5+j*.22) for j in range(47)]; pp=paper('pp',(1,.90,.70),trans=.25,crinkle=.10,emit=.12); wt=paper('wt',(1,.97,.90),trans=.2,crinkle=.10,emit=.35); sk=paper('psk',(1,.80,.46),trans=.3,crinkle=.1,emit=.2); H=[]
    for sg in(-1,1):
        e=raw((0,.25+(.02 if sg>0 else 0),-5.0)); H.append(e); up=lambda q:[(x,z+5) for x,z in q]; poly(up(rip+[(sg*12,5.1),(sg*12,-5)]),e,pp); poly(up(rip+[(x-sg*(.10+.06*math.sin(j*1.7)),z) for j,(x,z) in enumerate(rip[::-1])]),e,wt,.07+(.02 if sg<0 else 0),.006)
        inn=[(x,z) for x,z in rip if -2.55<z<2.75]; poly(up(inn+[(sg*4.9,inn[-1][1]),(sg*4.9,inn[0][1])]),e,sk,-.045,.006)
        def L(f0,m,y): z0=f0(0); eg=[(a,b) for a,b in rip if -2.5<b<z0]; x0=eg[-1][0]; poly(up(eg+[(lerp(x0,sg*4.9,i/40),f0(lerp(x0,sg*4.9,i/40))) for i in range(41)]+[(sg*4.9,eg[0][1])]),e,m,y,.006)
        L(lambda x:-.55+.35*math.sin(x*.9+1),mat(5),-.07); L(lambda x:-1.15+.22*math.sin(x*1.3+2),mat(4),-.10); L(lambda x:-1.75+.10*abs(math.sin(x*3)),paper('w0',(.98,.72,.34),trans=.3,crinkle=.1,emit=.15),-.13)
        if sg>0: poly(up(disc(2.7,1.35,.72,50)),e,paper('psn',(1,.22,.015),trans=.2,crinkle=.1,emit=.12),-.055,.006)
        for x,h in((3.9,2.6),(3.1,1.9)): palm2(sg*x,5-1.35,h,mat(3 if h>2 else 4),e,-.16,-.3*sg,.08,x)
        if sg<0: b=patrol((-1.9,-.18,5-1.75),.62,3,e)
    def P(f,q,M):
        a=.035*ease((f-22)/5)+.05*ease((f-30)/5)+.10*ease((f-37)/6); o=ease((f-44)/14)
        for sg,e in zip((-1,1),H): e.rotation_euler.y=sg*(a+.38*o); e.location.x=sg*(6.5*o); e.location.z=-5-2*o
        return lerp(1.05,1,o)
    POSE=P
SONGS=[('女武神的騎行','華格納'),('Satisfaction','滾石樂團'),('Suzie Q','勞軍表演'),('The End','The Doors')]
def shot_record():
    global POSE,TOTAL,LTS; TOTAL=128; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); bg=sky((1,.80,.46),.34,4.2); pl=pc((-2.15,1.6,.15)); poly([(-3.15,-2.75),(3.1,-2.7),(3.15,2.75),(-3.1,2.7)],pl,mat(2),.06,.05); poly([(-2.95,-2.55),(2.9,-2.5),(2.95,2.55),(-2.9,2.5)],pl,mat(1),0,.01)
    D=raw((-2.15,1.45,.15)); poly(disc(0,0,2.35,90),D,I,0,.012); gr=paper('grv',(.13,.055,.035),trans=0,crinkle=.05); [poly(disc(0,0,r0,80),D,gr,-.018,.003,[disc(0,0,r0-.035,80)]) for r0 in(2.2,1.98,1.76,1.54,1.32,1.10)]
    for a in(0,math.pi): poly([(math.cos(a+t)*r0,math.sin(a+t)*r0) for t,r0 in((-.16,1.0),(-.16,2.28),(-.05,2.29),(.06,2.29),(.16,2.28),(.16,1.0))],D,paper('shn',(.24,.10,.06),trans=0,crinkle=.05),-.028,.003)
    lb=paper('lbl',(1,.24,.02),trans=.1,crinkle=.1,emit=.12); poly(disc(0,0,.78,60),D,lb,-.04,.006); poly(star(.42,.17),D,paper('ls',(1,.88,.62),trans=.1,emit=.2,crinkle=.1),-.055,.005); poly(disc(0,0,.07,16),D,I,-.07,.01)
    A=raw((.42,1.2,2.25)); poly(disc(0,0,.26,30),A,mat(5)); poly([(-.05,0),(.05,0),(.02,-2.0),(-.42,-2.75),(-.52,-2.70),(-.09,-1.98)],A,paper('arm',(.95,.72,.40),trans=.1,crinkle=.08,emit=.1),-.03,.012); poly([(-.36,-2.55),(-.22,-2.68),(-.46,-3.02),(-.62,-2.90)],A,I,-.05,.012)
    CD=[];IC=[]
    for i,(t,s) in enumerate(SONGS):
        CD.append(card(t,3.45,-1.05,.9,1.75,.72,.46 if i==0 else .50,i,False,s)); e=pc((3.45,1.2,1.25),None,.03,i); IC.append(e)
        if i==0: heli2((-.35,0,-.1),1.35,e)
        if i==1: patrol((0,0,-.3),1.1,5,e)
        if i==2: poly(star(.95,.40),e,paper('gst',(1,.55,.06),trans=.3,emit=.3,crinkle=.1)); poly(star(.55,.23),e,I,-.03)
        if i==3: palm2(-.55,-.8,1.9,I,e,0,-.2,.07,1); palm2(.6,-.8,1.6,I,e,0,.2,.07,2); flames(0,-.8,1.5,e,4,-.05,3,.42)
    NT=[]; r=random.Random(2)
    for i in range(6): e=raw((0,1.0,0)); poly([(.10+.17*math.cos(t),.12*math.sin(t)) for t in [2*math.pi*j/20 for j in range(20)]],e,I); poly([(.22,.03),(.27,.03),(.27,.78),(.52,.55),(.55,.62),(.27,.95),(.22,.95)],e,I); NT.append((e,r.uniform(-4.2,.0),r.random()))
    SK=[(1,.80,.46),(1,.62,.26),(1,.42,.14),(.72,.09,.03)]; LC=[(1,.24,.02),(1,.55,.05),(.85,.10,.05),(.35,.03,.02)]
    def P(f,q,M):
        D.rotation_euler.y=f*.21; A.rotation_euler.y=-.34*(1-ease((f-3)/7))+.0035*f+.012*math.sin(f*.9); u=min(3,f/32); k=min(3,f//32); w=k+ease((f-k*32-27)/5) if k<3 else 3; setcol(bg,mixc(SK,w)); setcol(lb,mixc(LC,w))
        for i,(c,e) in enumerate(zip(CD,IC)):
            t=back((f-i*32-1)/8); o=ease((f-i*32-27)/5) if i<3 else 0; M(c,((1-t)*6+o*6.5,0,0)); M(e,(0,0,(1-t)*4.5+o*4.5))
        for e,x,p in NT: t=(f*.022+p)%1; on=f>9; e.location=(x+.35*math.sin(t*7+p*6),1.0,-1.2+4.6*t); s=math.sin(math.pi*t)*.8; e.scale=(s,1,s) if on and s>.02 else (.0001,)*3; e.rotation_euler.y=.3*math.sin(t*9)
        return 1
    POSE=P
def shot_tape():
    global POSE,TOTAL,LTS; TOTAL=95; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((1,.42,.10),.38); sn=sunp((-2.9,5.2,1.9),1.5); frame(I,1.7); hills(4.4,-.75,.22,mat(5),2); s=pc((3.9,3.6,-1.15)); huts(s,mat(3),((-1.0,.7),(.6,.8))); [palm2(x,-1.4,h,mat(3),None,3.7,.3,.07,x) for x,h in((1.7,2.0),(6.0,2.6),(5.6,1.9))]; [person(3.2+i*.42,-1.55,.62,mat(2),None,skirt=i%2,y=3.2,ph=i) for i in range(4)]; hills(2.6,-1.75,.10,mat(3),6)
    B=pc((-2.5,.9,-.75)); poly([(-2.6,-1.75),(2.55,-1.7),(2.6,1.75),(-2.55,1.8)],B,I,.04,.05); poly([(-2.42,-1.58),(2.38,-1.54),(2.42,1.58),(-2.38,1.62)],B,mat(2),-.02,.008); RL=[]
    cr=paper('crm',(1,.84,.55),trans=.15,crinkle=.1,emit=.15)
    for x in(-1.22,1.22):
        e=raw((x,-.06,.52),B); hs=[[(math.cos(a+t)*r0,math.sin(a+t)*r0) for t,r0 in((-.42,.42),(-.46,.82),(0,.88),(.46,.82),(.42,.42),(0,.36))] for a in(0,2.094,4.189)]; poly(disc(0,0,1.0,60),e,cr,0,.01,hs); poly(disc(0,0,.90,50),e,I,.03,.005); poly(disc(0,0,.13,20),e,I,-.02,.01); RL.append(e)
    poly([(-1.22,-.52),(-.5,-.86),(.5,-.86),(1.22,-.52),(1.22,-.57),(.52,-.92),(-.52,-.92),(-1.22,-.57)],B,I,-.05,.005); poly(rect(-.5,-1.02,.5,-.72),B,cr,-.06,.01); VU=raw((1.55,-.08,-1.35),B); poly([(1.55+.62*math.cos(t),-1.40+.55*math.sin(t)) for t in [math.pi*j/20 for j in range(21)]],B,cr,-.06,.006); poly([(-.02,0),(.02,0),(.008,.48),(-.008,.48)],VU,I,-.02,.005)
    BT=[]
    for i in range(4): e=raw((-2.0+i*.52,-.06,-1.2),B); poly(rect(-.2,-.17,.2,.17),e,mat(5) if i else paper('red',(.9,.06,.02),trans=.1,emit=.2,crinkle=.1),0,.02); BT.append(e)
    HN=pc((1.15,1.0,.25),None,.01); poly([(-.95,-.22),(-.2,-.30),(1.0,-1.05),(1.12,-1.0),(1.12,1.0),(1.0,1.05),(-.2,.30),(-.95,.22)],HN,I); poly([(1.0,-1.05),(1.2,-1.0),(1.2,1.0),(1.0,1.05)],HN,mat(4),-.03); poly([(-.35,-.28),(-.15,-.30),(-.05,-2.6),(-.45,-2.6)],HN,I,.03); WV=[]
    wv=paper('wv',(1,.90,.64),trans=.4,crinkle=.05,emit=.45)
    for i in range(4): e=raw((1.7,1.15+.02*i,.25)); T=[-.72+1.44*j/24 for j in range(25)]; poly([(math.cos(t),math.sin(t)) for t in T]+[(math.cos(t)*.90,math.sin(t)*.90) for t in T[::-1]],e,wv,0,.006); WV.append(e)
    lf=pc((4.3,1.0,2.4)); poly([(-.22,0),(-.08,.08),(.1,.07),(.24,.0),(.08,-.07),(-.08,-.07)],lf,mat(3))
    def P(f,q,M):
        st=f>=58; ff=min(f,58); 
        for i,e in enumerate(RL): e.rotation_euler.y=ff*.24
        VU.rotation_euler.y=(q.uniform(-.15,.95) if not st else -.95*ease((f-57)/4)); M(B,(0,0,.03*math.sin(f*1.3) if not st else 0)); M(HN,(q.uniform(-.02,.02) if not st else 0,0,0)); BT[0].location.y=-.06+(.05 if st else 0); BT[0].scale=(1,1,.8 if st else 1)
        for i,e in enumerate(WV): u=(f*.055+i/4)%1; g=.9+3.6*u; e.scale=(g,1,g) if not st else (.0001,)*3
        g=ease((f-58)/6); setcol(sk,mixc([(1,.42,.10),(1,.93,.74)],g)); PIECES_SWAY[0]=lerp(1.6,.35,g); t=cl((f-62)/33); M(lf,(-1.2*t+.5*math.sin(t*9),0,(3 if f<62 else 1.6)-4.2*t)); lf.rotation_euler.y=.6*math.sin(t*9+1); lf['b0']=lf.rotation_euler.y
        return 1
    POSE=P
def shot_cinema():
    global POSE,TOTAL,LTS; TOTAL=105; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((1,.66,.26),.55); S=sunp((-.8,5.0,1.2),1.5,None,col=(1,.17,.01)); WV=[waves(4.4-.5*i,-.55-.28*i,.10+.02*i,.9+.2*i,mat(5-i)) for i in range(3)]; W=pc((0,2.6,0)); poly([(-14,-9),(14,-9),(14,10),(-14,10)],W,mat(1),0,.03,[rect(-4.7,-1.25,4.7,3.15)]); poly(rect(-4.95,-1.5,4.95,3.4),W,I,-.03,.02,[rect(-4.7,-1.25,4.7,3.15)])
    for sg in(-1,1): [poly([(sg*(5.05+.55*i),9),(sg*(5.75+.55*i),9),(sg*(5.65+.55*i+.1*math.sin(i)),-9),(sg*(5.15+.55*i),-9)],pc((0,2.3-.06*i,0),None,.004,i),mat(2 if i%2 else 1)) for i in range(4)]
    hs=[heli2(q[:3],q[3]) for q in((6.5,3.9,2.3,1.0),(7.6,3.7,1.35,1.35),(9.0,4.0,2.55,.8),(9.6,3.5,.75,1.6),(11.5,3.8,2.0,1.1))]; F=[]
    for i in range(6): e=raw((-4.2+i*1.7,3.0,-1.5)); flames(0,0,2.6,e,3,0,i+20,.6); F.append(e)
    AU=[]; r=random.Random(7)
    for row,(y,z,h,n) in enumerate(((1.7,-2.15,.44,11),(.9,-2.65,.54,9),(.0,-3.25,.68,8))):
        for i in range(n):
            x=(i-(n-1)/2)*(1.08+.16*row)+(.4 if row%2 else 0); e=pc((x,y,z),None,.03,r.uniform(0,6)); poly(disc(0,h*1.15,h*.42,26),e,I); poly([(-h*.16,h*.7),(h*.16,h*.7),(h*.75,h*.45),(h*.85,-.8),(-h*.85,-.8),(-h*.75,h*.45)],e,I); se=pc((x,y-.05,z)); poly([(-h*.62,-1),(h*.62,-1),(h*.62,h*.42),(h*.45,h*.60),(-h*.45,h*.60),(-h*.62,h*.42)],se,mat(3)); a=raw((0,.01,0),e)
            for sg in(-1,1): poly([(sg*h*.6,h*.45),(sg*h*.8,h*.3),(sg*h*1.0,h*1.55),(sg*h*.86,h*1.6)],a,I)
            AU.append((e,a,row,i,r.uniform(28,42)))
    ME=pc((.35,1.35,-2.6)); me=person(0,0,1.75,I,ME)
    def P(f,q,M):
        for j,e in enumerate(WV): M(e,(.05*f*(1+.3*j),0,.04*math.sin(f*.4+j)))
        for i,h in enumerate(hs): M(h,(-.17*f*(1+.12*i),0,.08*math.sin(f*.4+i)))
        g=ease((f-52)/14); 
        for i,e in enumerate(F): t=back((f-50-i*2)/9) if f>50+i*2 else 0; e.scale=(1,1,max(.0001,t)) if t>0 else (.0001,)*3
        setcol(sk,mixc([(1,.66,.26),(1,.25,.05)],g))
        for e,a,row,i,t0 in AU: up=back((f-t0)/6) if f>t0 else 0; dn=ease((f-70-i)/8); v=up*(1-dn); a.scale=(1,1,v) if v>.02 else (.0001,)*3; M(e,(0,0,.05*abs(math.sin(f*.8+i))*v))
        t=ease((f-68)/8); w=cl((f-78)/27); M(ME,(5.9*w,0,-1.9*(1-t)+.05*abs(math.sin(f*.7))*(1 if 0<w<1 else 0))); return lerp(1.35,1.5,g)
    POSE=P
def shot_voice():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((.98,.55,.20),.36); S=sunp((0,5.2,.9),1.9,None,col=(1,.20,.012)); hills(4.4,-.85,.2,mat(5),3); G=[(.84,.62,.28),(.72,.44,.16),(.52,.24,.08)]; [hills(y,z,.08,paper(f'g{i}',G[i],trans=.3,crinkle=.12),i+2) for i,(y,z) in enumerate(((3.4,-1.2),(2.5,-1.6),(.9,-2.5)))]; frame(I,.2)
    [palm2(sg*x,-1.8,h,mat(3),None,2.7,-.3*sg,.09,x) for sg in(-1,1) for x,h in((4.2,2.6),(5.5,3.4))]; r=random.Random(3); rc=paper('rice',(.62,.36,.10),trans=.4,crinkle=.1); [reeds(-7,7,z,46,rc,pc((0,y,0),None,.004,z),r,.5) for y,z in((2.4,-1.5),(1.6,-2.0))]
    W=pc((0,2.0,-1.75)); person(0,0,1.25,I,W,hat=1,skirt=1); kid=person(-.62,0,.78,I,W,y=.02,ph=2); poly([(.10,.92),(.14,.84),(.46,.62),(.50,.68)],W,I,-.01); poly([(.40,.52),(.72,.52),(.68,.72),(.44,.72)],W,paper('bsk',(.70,.40,.14),trans=.2,crinkle=.1),-.02); FR=[pc((x,2.2,-1.7),None,.02,x) for x in(-2.0,1.9,2.7)]; [person(0,0,h,I,e,hat=ht,skirt=sk_) for e,h,ht,sk_ in zip(FR,(1.05,1.0,.7),(1,0,0),(0,1,0))]
    SO=[]; 
    for x,h,y in((-3.3,4.7,.35),(-1.15,5.0,.15),(1.25,4.9,.25),(3.5,4.6,.4)): e=pc((x,y,-3.4),None,.006,x); person(0,0,h,I,e,hat=2); poly([(-.10*h,.52*h),(-.13*h,.46*h),(.24*h,.70*h),(.42*h,.80*h),(.43*h,.83*h),(.22*h,.745*h)],e,paper('gun',(.10,.045,.03),trans=0,crinkle=.1),-.05); SO.append(e)
    def P(f,q,M):
        g=ease((f-30)/26); 
        for i,e in enumerate(SO): sg=-1 if i<2 else 1; t=ease((f-28-3*(i in(0,3))*0-4*(i in(1,2)))/20); st=.06*abs(math.sin(f*.8+i))*(0<t<1); M(e,(sg*9.5*t+.05*math.sin(f*.15+i),0,st))
        w=ease((f-54)/26); s=1+.85*w; W.scale=(s,)*3; M(W,(0,-.55*w,-.62*w+.04*abs(math.sin(f*.6))*(0<w<1))); S.scale=(1+.35*g,)*3; M(S,(0,0,.55*g)); setcol(sk,mixc([(.98,.55,.20),(1,.90,.66)],g)); return lerp(.75,1.05,g)
    POSE=P
def shot_dream():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3),sun=520); I=ink(); sky((.30,.10,.12),.30); mo=pc((3.9,5.2,2.2)); poly(disc(0,0,.85,60),mo,paper('mn',(1,.84,.52),trans=.4,emit=.7,crinkle=.1)); ct=pc((0,4.2,-1.6)); r=random.Random(5); x=-9
    wl_=glow('win',(1,.55,.16),1.6)
    while x<9: w=r.uniform(.8,1.5); h=r.uniform(1.0,2.7); poly(rect(x,-3,x+w,h),ct,paper('cty',(.15,.045,.05),trans=.2,crinkle=.1),r.uniform(0,.1)); [poly(rect(x+w*a,h*b,x+w*a+.12,h*b+.16),ct,wl_,-.12,.004) for a in(.2,.6) for b in(.45,.7) if r.random()<.6]; x+=w+.05
    B=pc((-2.7,2.0,-2.6)); fa=paper('fac',(.42,.07,.045),trans=.2,crinkle=.13); poly(rect(-3.8,-2,2.5,4.2),B,fa,0,.03,[rect(.1,0,1.5,2.35),rect(-2.9,.75,-.6,2.2)]); gl_=paper('gin',(1,.55,.16),trans=.5,emit=.9,crinkle=.1); poly(rect(-3.2,-.2,1.7,2.6),B,gl_,.35); [person(-2.4+i*.62,.5,1.25,I,B,skirt=i%2,y=.2,arms=i%2,ph=i) for i in range(3)]; poly([(-3.1,2.25),(-.4,2.25),(-.2,1.95),(-3.3,1.95)],B,mat(3),-.12); poly([(-.1,2.62),(1.7,2.62),(1.9,2.3),(-.3,2.3)],B,mat(3),-.12)
    lit=glow('neo',(1,.30,.08),5); sgn=pc((-.7,-.18,3.45),B,.01); poly([(-2.75,-.55),(2.75,-.55),(2.75,.55),(-2.75,.55)],sgn,I); text('DREAMLAND',(0,-.05,-.02),.74,lit,sgn); bb=glow('bulb',(1,.62,.22),7); BL=[raw((0,-.05,0),sgn) for _ in range(2)]; pts=[(-2.6+i*.4,z) for z in(-.45,.45) for i in range(14)]; [poly(disc(a,b,.045,10),BL[i%2],bb,0,.006) for i,(a,b) in enumerate(pts)]
    gr=pc((0,1.3,-2.5)); poly(rect(-14,-6,14,0),gr,mat(1)); G=pc((-1.80,1.0,-2.55)); h=1.75; person(0,0,h,I,G,skirt=1); poly([(-.10*h,.96*h),(.02*h,1.0*h),(.11*h,.92*h),(.13*h,.62*h),(.08*h,.60*h),(.06*h,.84*h)],G,I,-.01); AR=raw((.09*h,-.02,.73*h),G); poly([(0,.05),(.62,.05),(.64,-.02),(0,-.06)],AR,I); PP=raw((0,.9,0)); poly([(-.34,-.24),(.33,-.22),(.35,.24),(-.33,.22)],PP,paper('vis',(1,.93,.74),trans=.3,crinkle=.15,emit=.8),0,.006); text('VISA',(0,-.03,0),.22,I,PP,.006); H=heli2((1.6,3.3,4.9),1.15); H.scale.x=-1
    def P(f,q,M):
        k=(f//3)%2; BL[k].scale=(1,)*3; BL[1-k].scale=(.0001,)*3
        d=ease((f-10)/22); u=ease((f-40)/56); M(H,(.6*d+5.4*u,0,-2.9*d+1.3*u+.08*math.sin(f*.4))); a=lerp(-.25,-.95,ease((f-34)/8)); AR.rotation_euler.y=a+.05*math.sin(f*.5)
        hx=-1.80+.09*h+.72*math.cos(a); hz=-2.55+.73*h-.72*math.sin(a); t=cl((f-44)/52); PP.location=(hx+7.6*t**1.2+.35*math.sin(t*11),.9,hz+3.6*t**.8+.35*math.sin(t*15)); PP.rotation_euler.y=.1*math.sin(f*.4)+(1.2*math.sin(t*12) if t>0 else 0); PP.scale=(max(.25,abs(math.cos(t*14)))if t>0 else 1,1,1); M(G,(.35*ease((f-52)/18),0,0)); return 1
    POSE=P
def shot_lie():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sky((1,.74,.38),.38); dv=pc((0,1.0,0)); poly([(-.09,-9),(.09,-9),(.09,9),(-.09,9)],dv,I,0,.05); frame(I,.7)
    hills(4.3,-1.2,.2,mat(4),2); hills(2.6,-1.95,.10,mat(3),6); L=pc((-3.1,3.0,-1.7)); huts(L,mat(2),((-1.6,.6),(0,.7),(1.5,.6))); FL_=[]
    for i,x in enumerate((-4.7,-3.2,-1.7)): e=raw((x,2.8,-1.9)); flames(0,0,1.9,e,3,0,i+3,.4); FL_.append(e)
    jt=jet((1.0,2.75,2.1),1.25); BM=[]
    for i in range(3): e=raw((0,2.35,0)); poly([(-.20,0),(-.12,.07),(.12,.07),(.18,.02),(.26,.09),(.26,-.09),(.18,-.02),(.12,-.07),(-.12,-.07)],e,I); BM.append(e)
    mk=pc((3.7,1.9,0)); poly(rect(-3.6,-9,14,10),mk,paper('rb2',(1,.80,.48),trans=.35,crinkle=.1,emit=.22),.6); poly(rect(-3.6,-9,14,-1.95),mk,mat(3)); PL=pc((3.35,1.5,-.85),None,.004); s=2.15; poly([(x*s,z*s) for x,z in((-1.12,-.04),(-.95,.12),(-.62,.22),(-.42,.40),(-.05,.42),(.12,.24),(.72,.22),(.98,.72),(1.2,.72),(1.12,.10),(1.0,-.12),(-.7,-.18))],PL,paper('pln',(.30,.085,.04),trans=.1,crinkle=.12)); poly([(x*s,z*s) for x,z in((-.50,.24),(-.38,.36),(-.08,.37),(.02,.24))],PL,lib.M['rb2'],-.03,.006)
    for a in(-.55,.45): poly(rect(a*s-.04,-.52*s,a*s+.04,-.14*s),PL,I,.02); poly(disc(a*s,-.50*s,.17,24),PL,I)
    ld=pc((2.15,1.2,-2.0)); [poly(q,ld,I) for q in([(-.5,0),(-.42,0),(.02,1.35),(-.06,1.35)],[(.5,0),(.42,0),(-.04,1.35),(.04,1.35)],rect(-.28,.62,.28,.68),rect(-.4,.28,.4,.34))]; mn=person(2.15,-.72,1.25,I,None,y=1.1); AR=raw((.13,-.02,.88),mn); poly([(0,.05),(.52,.04),(.52,-.03),(0,-.06)],AR,I); poly(rect(.50,-.03,.78,.03),AR,paper('brs',(1,.88,.62),trans=.1,emit=.3,crinkle=.05)); TX=[]
    wt=paper('wtx',(1,.93,.78),trans=.1,crinkle=.05,emit=.6)
    for i,c in enumerate('#@*!'): e=raw((3.0+i*.46,1.4,-.80)); text(c,(0,0,0),.62,wt,e,.012); TX.append(e)
    def stamp(t,x,col,n):
        e=raw((x,.55,1.45)); m=paper(n,col,trans=.1,crinkle=.12,emit=.35); w=1.55; poly([(-w,-.72),(w,-.72),(w,.72),(-w,.72)],e,m,.0,.02,[[(-w+.13,-.59),(w-.13,-.59),(w-.13,.59),(-w+.13,.59)]]); poly(rect(-w+.13,-.59,w-.13,.59),e,paper('stb',(1,.90,.66),trans=.1,crinkle=.1,emit=.3),.02,.008); text(t,(0,-.03,0),.86,m,e); return e
    S1=stamp('可以',-3.1,(.30,.30,.05),'sg1'); S2=stamp('不可以',3.15,(.88,.05,.02),'sg2')
    def P(f,q,M):
        M(jt,(-.27*f,0,.05*math.sin(f*.4)))
        for i,e in enumerate(BM): t0=9+i*4; t=(f-t0)/9; e.location=(1.0-.27*t0-.12*(f-t0)-.0,2.35,1.95-3.9*t*t) if 0<=t<=1 else (0,2.35,40); e.rotation_euler.y=-.9*cl(t)
        for i,e in enumerate(FL_[::-1]): t=back((f-17-i*4)/7) if f>17+i*4 else 0; e.scale=(1,1,t) if t>0 else (.0001,)*3
        for i,e in enumerate(TX): on=f>=46+i*5; e.scale=(1,)*3 if on else (.0001,)*3
        AR.rotation_euler.y=-.25+(.35*math.sin(f*1.3) if 42<f<66 else 0); M(mn,(.0,0,0))
        for e,t0,a in((S1,34,.12),(S2,74,-.12)): t=cl((f-t0)/4); e.scale=(lerp(3.2,1,t*t),)*3 if f>=t0 else (.0001,)*3; e.rotation_euler.y=a; e.location.z=1.45+(.05*math.cos((f-t0)*2) if t0+4<=f<t0+7 else 0)
        return 1
    POSE=P
def shot_circle():
    global POSE,TOTAL,LTS; TOTAL=120; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sky((1,.72,.36),.38); sunp((0,5.2,.9),2.5,None,col=(1,.17,.01)); frame(I,1.1); cz=-3.15; R=2.75; W=raw((0,1.6,cz)); poly([(math.cos(t)*(R+.10*math.sin(9*t)),math.sin(t)*(R+.10*math.sin(9*t))) for t in [2*math.pi*j/180 for j in range(180)]],W,mat(1)); poly(disc(0,0,R*.80,90),W,mat(2),-.03); poly(disc(0,0,R*.58,80),W,mat(3),-.06); poly(disc(0,0,R*.34,60),W,mat(4),-.09); N=6; ST=[]
    for i in range(N): e=raw((0,.06,0),W); e.rotation_euler.y=2*math.pi*i/N; ST.append(raw((0,0,R-.05),e))
    s=ST[0]; [palm2(x,-.15,h,I,s,.05,.25*x,.07,x+2) for x,h in((-1.0,1.7),(.0,2.1),(.9,1.6))]; flames(0,-.1,1.35,s,5,-.05,2,.42)
    s=ST[1]; poly([(-1.1,0),(1.1,0),(1.1,1.35),(-1.1,1.35)],s,mat(1),.03,.012,[rect(-.45,.55,.45,1.1)]); poly(rect(-1.25,1.35,1.25,1.5),s,I); poly([(-.8,0),(-.8,.45),(-.72,.45),(-.72,.2),(.72,.2),(.72,.32),(.8,.32),(.8,0)],s,I,-.04); poly([(-.7,.2),(-.7,.32),(-.2,.38),(.2,.3),(.35,.5),(.6,.3),(.65,.2)],s,I,-.05); poly(disc(-.62,.36,.10,18),s,I,-.05)
    s=ST[2]; heli2((0,0,1.75),.85,s,I); huts(s,mat(1),((-.75,.45),(.75,.45)),.04,-.15)
    s=ST[3]; poly([(-1.4,.0),(-1.3,.16),(1.3,.16),(1.4,0)],s,mat(5),.02); patrol((0,0,.12),.85,4,s)
    s=ST[4]; [poly(rect(x-.07,-.2,x+.07,1.6),s,I) for x in(-.85,.85)]; poly(rect(-1.45,.45,1.45,.55),s,I); bb=glow('bulb',(1,.62,.22),7); [poly(disc(-.85+1.7*j/8,1.5-.75*4*(j/8)*(1-j/8),.05,12),s,bb,-.04,.006) for j in range(9)]
    s=ST[5]; temple2((0,.03,-.1),.72,s,paper('cmp',(.46,.05,.022),trans=.3,crinkle=.12)); person(0,.62,.5,I,s,y=-.05); [flames(x,-.05,.6,s,1,-.05,int(x*9)) for x in(-1.35,1.35)]; SW[0]=2*math.pi*6/120
    def P(f,q,M): W.rotation_euler.y=-2*math.pi*f/120; return 1
    POSE=P
def shot_stars():
    global POSE,TOTAL,LTS; TOTAL=64; reset(); rg,LTS=rig(tgt=(0,2,.3)); W=base_bg(0); I=ink(); g=paper('gst',(1,.55,.04),trans=.25,emit=.40,crinkle=.12); g2=paper('gs2',(1,.80,.30),trans=.25,emit=.45,crinkle=.1); BD=pc((0,.55,.55),None,.004); poly([(-5.3,-1.15),(5.25,-1.2),(5.3,1.2),(-5.25,1.15)],BD,paper('stb2',(.50,.075,.03),trans=.15,crinkle=.13)); [poly(rect(x-.012,1,x+.012,9),BD,I,.03,.004) for x in(-4,4)]; ST=[]
    for i in range(5): x=-4+2*i; poly(star(.92,.40,x,-.05),BD,I,-.03,.006); e=pc((x,.35,.50),None,.02,i); poly(star(.86,.375),e,g); poly(star(.52,.225),e,g2,-.03,.006); ST.append(e)
    def P(f,q,M):
        for j,e in enumerate(W): M(e,([.25,-.35,.5][j]*math.sin(f*.22+j),0,.03*math.sin(f*.4+j)))
        for i,e in enumerate(ST): t0=6+i*10; t=cl((f-t0)/4); s=lerp(2.6,1,t*t) if f>=t0 else .0001; s*=1+.12*math.sin(math.pi*cl((f-t0-4)/4)); e.scale=(s,1 if s>.01 else .0001,s)
        return 1
    POSE=P
def shot_thanks():
    global POSE,TOTAL,LTS; TOTAL=90; reset(); E=cave(); sk=sky((1,.90,.66),.42); S=sunp((1.3,4.94,.9),1.5); Rv=riverV(None,.42); B,_=patrol((.15,.28,-2.75),.95,2); R_,LTS=rig(); BR=[]
    for i in range(5): e=pc((-1.6+i*.55,3.9,1.2+.25*(i%2)),None,.05,i); a=raw((0,0,0),e); poly([(-.30,.12),(-.15,.16),(0,.02),(.15,.16),(.30,.12),(.15,.09),(0,-.05),(-.15,.09)],a,ink(),0,.006); BR.append((e,a))
    T=card('謝謝觀看',0,.35,-.9,2.5,.72,.92)
    def P(f,q,M):
        w=ease(f/70); B.scale=(lerp(1,.30,w),)*3; M(B,(lerp(0,1.00,w)+.45*math.sin(w*5)*(1-w),0,lerp(0,1.34,w)+.02*math.sin(f*.5))); M(S,(0,0,.75*ease(f/60)))
        for i,(e,a) in enumerate(BR): M(e,(.05*f,0,.02*f+.05*math.sin(f*.5+i))); a.scale.z=math.cos(f*1.1+i)*.9+.1
        t=back((f-58)/12); M(T,(0,0,(1-t)*6)); return 1
    POSE=P

def shot_storm():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((.95,.62,.28),.36); hills(4.4,-.9,.3,mat(4),1); hills(3.4,-1.4,.2,mat(3),4); frame(I,1.7)
    PL=[palm2(x,-1.9,h,mat(2),None,2.9,.3,.09,x) for x,h in((-5.0,3.3),(-3.7,2.6),(4.3,3.0),(5.6,3.7))]; S=pc((.4,2.3,-2.0)); d=mat(1); HT=[]
    for x,w in((-1.9,.95),(.5,1.1),(2.7,.9)):
        b=pc((x,0,0),S); poly(rect(-w*.7,.3,w*.7,1.0),b,d,0,.012,[rect(-.15,.32,.15,.8)]); [poly(rect(w*q-.035,-.8,w*q+.035,.4),b,d) for q in(-.6,-.2,.2,.6)]; rf=pc((x,-.05,.95),S); poly([(-w,-.05),(w,-.05),(w*.45,.62),(-w*.45,.62)],rf,paper('rf',(.62,.17,.05),trans=.25,crinkle=.14)); HT.append((b,rf))
    hills(1.5,-2.35,.05,mat(0),4); C=pc((-2.7,1.0,-2.7)); [poly(q,C,I,.03) for q in([(-.05,1.2),(.05,1.2),(-.62,-.5),(-.72,-.5)],[(-.05,1.2),(.05,1.2),(.72,-.5),(.62,-.5)],rect(-.04,-.5,.04,1.2))]; HD=pc((0,-.02,1.25),C,.01); poly([(-.55,-.05),(.45,-.05),(.45,.50),(-.55,.50)],HD,I); poly([(.45,.08),(.85,-.02),(.85,.48),(.45,.38)],HD,I); [poly(disc(x,.78,.29,30),HD,I,0,.012,[disc(x+.12*math.cos(a),.78+.12*math.sin(a),.06,12) for a in(0,2.1,4.2)]) for x in(-.36,.24)]
    DR=person(-4.05,-2.62,1.55,I,None,y=1.0,arms=1); CH=pc((-.9,1.0,-2.45)); [poly(q,CH,I) for q in([(-.35,0),(-.27,0),(.35,.62),(.27,.62)],[(.35,0),(.27,0),(-.35,.62),(-.27,.62)],rect(-.42,.60,.42,.68),rect(.33,.6,.41,1.45))]; poly(rect(.28,1.08,.45,1.45),CH,I,-.02)
    rn=paper('rain',(.80,.84,.78),trans=.5,crinkle=.05,emit=.35); R1=raw((0,.45,0)); r=random.Random(5); RN=[]
    for i in range(64): e=raw((r.uniform(-8,8),r.choice((.45,1.3,2.1)),0),None); poly([(-.012,0),(.012,0),(.30,.95),(.276,.95)],e,rn,0,.004); RN.append((e,r.uniform(-8,8),r.random(),r.uniform(.20,.30)))
    LF=[]; lm=mat(3)
    for i in range(14): e=raw((0,.8,0)); poly([(-.22,0),(0,.07),(.22,0),(0,-.07)],e,lm,0,.005); LF.append((e,r.uniform(-3,2.6),r.random()*50,r.uniform(.24,.42)))
    def P(f,q,M):
        g=ease((f-14)/24); u=ease((f-84)/14)*.35; setcol(sk,mixc([(.95,.62,.28),(.46,.27,.18)],g))
        for i,e in enumerate(PL): e['b0']=-(.42*g+.07*g*math.sin(f*.9+i))*(1-u) if 0 else (.42*g+.07*g*math.sin(f*.9+i))
        for i,(e,x,t,v) in enumerate(RN): z=((t*9-f*v*2.2)%9)-4.0; on=f>16+i*.3; e.location=((x-z*.30+20)%16-8 if on else 60,e.location.y,z)
        for i,(b,rf) in enumerate(HT):
            t0=(58,40,50)[i]; t=cl((f-t0)/20); sh=.05*g*math.sin(f*1.4+i*2); M(rf,(sh+9*t*t,-.4*t,sh*.4+3.2*math.sin(t*1.9))); rf['b0']=2.6*t if t>0 else .05*g*math.sin(f*1.7+i); b['b0']=(.05*g*math.sin(f*1.1+i)+.20*ease((f-t0-4)/16))
        C['b0']=.05*g*math.sin(f*1.2)+1.25*ease((f-66)/8)**2; M(C,(.45*ease((f-66)/8),0,.10*ease((f-66)/8))); t=cl((f-36)/26); M(CH,(8*t*t,0,1.1*abs(math.sin(t*7))*(1-t*.3))); CH['b0']=6*t
        M(DR,(.05*g*math.sin(f*1.0),0,0)); DR['b0']=-.16*g
        for i,(e,z,t0,v) in enumerate(LF): x=-9+((f+t0)*v)%18; e.location=(x if g>.3 else 60,.8,z+.4*math.sin(f*.4+i)); e.rotation_euler.y=f*.6+i
        return lerp(1.05,.86,g)+(.7 if f in(44,45,71) else 0)
    POSE=P
def shot_evac():
    global POSE,TOTAL,LTS; TOTAL=110; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((.96,.44,.16),.36); sunp((-3.4,5.2,1.1),1.25,None,col=(1,.24,.02)); ct=pc((0,4.3,-1.9)); r=random.Random(12); x=-9; cm=paper('ct2',(.50,.11,.045),trans=.3,crinkle=.12)
    while x<9: w=r.uniform(.7,1.5); h=r.uniform(.7,2.0); poly(rect(x,-3,x+w,h),ct,cm,r.uniform(0,.08)); x+=w+.05
    SM=[]; smk=paper('smk',(.23,.055,.03),trans=.2,crinkle=.12)
    for i,x in enumerate((-5.6,5.3)): e=pc((x,4.0,-.6),None,.03,i); [poly(disc(.22*math.sin(j*.9+i)+(j*.05)*(1 if j%2 else -1),j*.36,.20+.075*j,30),e,smk,.004*j,.004) for j in range(13)]; SM.append(e)
    B=pc((1.5,2.9,-1.9)); bm=paper('emb',(.74,.30,.10),trans=.25,crinkle=.12); poly(rect(-2.3,-3,2.3,2.05),B,bm,0,.02,[rect(-2.0+j*.72,.25+k*.72,-1.55+j*.72,.65+k*.72) for j in range(6) for k in range(2)]); poly(rect(-2.45,2.05,2.45,2.22),B,I,-.03); poly(rect(-2.35,-.10,2.35,.02),B,I,-.03); poly(rect(1.1,2.22,1.75,2.85),B,I,-.02); LD=[]
    for i in range(4): e=person(.10+i*.36,2.20,.62-.02*i,I,B,y=-.04,ph=i); LD.append(e)
    H=heli2((1.0,2.75,1.15),1.35)
    gm=I; G=pc((0,1.45,-3.2)); [poly(rect(x*.42-.030,-1,x*.42+.030,2.35),G,gm) for x in range(-19,20)]; [poly([(x*.42-.07,2.33),(x*.42+.07,2.33),(x*.42,2.56)],G,gm) for x in range(-19,20)]; poly(rect(-9,2.0,9,2.09),G,gm,-.01); poly(rect(-9,.55,9,.64),G,gm,-.01); frame(I,2.2)
    CR=[]; dk=paper('crd',(.11,.035,.024),trans=.05,crinkle=.1)
    for i in range(13): x=-5.2+i*.86+r.uniform(-.12,.12); h=r.uniform(1.65,2.05); CR.append(person(x,-3.35-.1*(i%2),h,dk,None,hat=1 if i%4==1 else 0,y=.9+.03*(i%3),arms=1 if i%3!=2 else 0,ph=i*1.3,skirt=i%2))
    K=pc((-1.9,.35,-4.05),None,.01); person(0,0,2.75,I,K,skirt=1); arm=raw((.26,-.02,2.02),K); poly([(-.05,.09),(1.05,.05),(1.12,-.03),(-.05,-.11)],arm,I); W=[]; wp=paper('pp3',(1,.90,.66),trans=.3,crinkle=.1,emit=.3)
    for i in range(9): e=raw((0,.7,0)); poly(rect(-.13,-.09,.13,.09),e,wp,0,.004); W.append((e,r.uniform(-4.5,5),r.uniform(.3,1.0)))
    def P(f,q,M):
        for i,e in enumerate(LD): t=cl((f-6-i*7)/9); M(e,((1.0-.10-i*.36-.0)*0-(.10+i*.36)*0+lerp(0,-1.2-i*.30,t),0,.05*abs(math.sin(f*.8+i))*(0<t<1))); hide(e,t>=1)
        u=ease((f-40)/26); v=ease((f-54)/50); M(H,(-.5*0+6.4*v*v,0,1.35*u+.9*v+.05*math.sin(f*.5))); H['b0']=.16*ease((f-52)/12); s=1-.45*v; H.scale=(-s,s,s) if 1 else (s,)*3
        up=ease((f-34)/14)
        for i,e in enumerate(CR): M(e,(.05*math.sin(f*.35+i),0,.12*abs(math.sin(f*.55+i*1.7))*(1-.8*ease((f-84)/14))+.10*up))
        arm.rotation_euler.y=lerp(.75,-.72,ease((f-38)/16))+.05*math.sin(f*.4)-1.2*0+lerp(0,1.35,ease((f-94)/12)); M(K,(0,0,.0))
        for i,(e,x,v_) in enumerate(W): t=cl((f-46-i*2)/50); e.location=(x+2.0*math.sin(t*5+i),.7,2.6-5.6*t) if 0<t<1 else (60,0,0); e.rotation_euler.y=t*9*v_+i; e.scale=(1,1,max(.2,abs(math.cos(t*13+i))))
        setcol(sk,mixc([(.96,.44,.16),(.55,.16,.07)],ease((f-70)/35))); return lerp(1,.78,ease((f-70)/35))
    POSE=P
def shot_hollow():
    global POSE,TOTAL,LTS; TOTAL=100; reset(); rg,LTS=rig(tgt=(0,2,.3)); I=ink(); sk=sky((.92,.40,.13),.36); S=sunp((0,5.2,.35),1.55,None,col=(1,.22,.012)); hills(4.4,-1.2,.25,mat(3),2); hills(3.3,-1.8,.18,mat(2),5); frame(I,.9)
    B=pc((0,1.7,-3.3),None,.006); OUT=[(-1.95,-1.4),(-1.85,1.4),(-1.72,2.35),(-1.25,2.85),(-.52,3.08),(-.50,3.38),(-.80,3.72),(-.92,4.25),(-.98,4.40),(-.95,4.98),(-.62,5.38),(0,5.52)]; full=OUT+[(-x,z) for x,z in OUT[::-1][1:]]; HOL=[(-.95,.55),(-1.12,1.35),(-1.0,2.1),(-.62,2.5),(0,2.6),(.62,2.5),(1.0,2.1),(1.12,1.35),(.95,.55),(.5,.15),(0,.05),(-.5,.15)]
    bd=paper('bdy',(.10,.035,.024),trans=.06,crinkle=.16); poly(full,B,bd,0,.03,[HOL]); rim=paper('rim',(.62,.17,.05),trans=.3,crinkle=.12); poly([(x*1.07,1.33+(z-1.33)*1.06) for x,z in HOL],B,rim,-.035,.008,[HOL]); [poly(disc(sg*.38,4.42,.15,24),B,rim,-.035,.006) for sg in(-1,1)]; [poly(disc(sg*.38,4.42,.085,20),B,I,-.05,.006) for sg in(-1,1)]; poly([(-.28,3.86),(.28,3.86),(.20,3.80),(-.20,3.80)],B,rim,-.035,.006)
    D=[]; cv=paper('cvr',(.23,.07,.035),trans=.1,crinkle=.14)
    for sg in(-1,1): e=raw((sg*1.22,-.09,1.33),B); q=[(-sg*1.24,-1.42),(-sg*1.24,1.38),(-sg*.6,1.32),(0,.85),(.0,-.85),(-sg*.6,-1.30)]; poly(q if sg<0 else q[::-1],e,cv,0,.014); poly(rect(*sorted((-sg*1.05,-sg*.75))[:1],-.35,max(-sg*1.05,-sg*.75),.10),e,rim,-.03,.006); D.append(e)
    st=paper('strw',(.98,.70,.26),trans=.3,crinkle=.1,emit=.2); r=random.Random(7); SW_=[]
    for i in range(46): e=raw((0,-.05,0),B); L=r.uniform(.35,.8); poly([(-L/2,-.018),(L/2,-.010),(L/2,.012),(-L/2,.018)],e,st,0,.004); SW_.append((e,r.uniform(-.85,.85),r.uniform(.35,2.3),r.uniform(0,3.1),r.uniform(0,26),r.uniform(-.8,1.6)))
    PL=[palm2(sg*x,-2.0,h,mat(1),None,2.7,-.3*sg,.09,x) for sg in(-1,1) for x,h in((4.4,2.7),(5.7,3.6))]
    def P(f,q,M):
        o=ease((f-18)/14); 
        for sg,e in zip((-1,1),D): e.scale.x=max(.05,1-1.0*o); e.location.x=sg*(1.22+.10*o)
        for i,(e,x,z,a,t0,w) in enumerate(SW_):
            t=cl((f-34-t0)/22); e.location=(x+(5.5+w)*t*t+.25*math.sin(t*6+i)*t,-.05-.5*t,z+w*.9*t-.4*t*t); e.rotation_euler.y=a+4*t+.03*math.sin(f*.8+i)*(o); e.scale=(.0001,)*3 if t>=1 else (1,)*3
        g=ease((f-58)/34); M(S,(0,0,-1.75*0+(-.95)*ease((f-40)/40))); S.scale=(1+.15*g,)*3; M(B,(0,0,.03*math.sin(f*.25))); PIECES_SWAY[0]=1+2*ease((f-30)/10)*(1-ease((f-70)/20)); return lerp(1.0,.85,g)
    POSE=P
{'storm':shot_storm,'evac':shot_evac,'hollow':shot_hollow,'open':shot_open,'river':shot_river,'heli':shot_heli,'village':shot_village,'end':shot_end,'fan':shot_fan,'book':shot_book,'ski':shot_ski,'napalm':shot_napalm,'puppet':shot_puppet,'rise':shot_rise,'kneel':shot_kneel,'loop':shot_loop,'sign':shot_sign,'trans':shot_trans,'apoc':shot_apoc,'record':shot_record,'tape':shot_tape,'cinema':shot_cinema,'voice':shot_voice,'dream':shot_dream,'lie':shot_lie,'circle':shot_circle,'stars':shot_stars,'thanks':shot_thanks}[SH]()
s=bpy.context.scene; s.render.use_persistent_data=False
vor=[(n,n.inputs['Scale'].default_value) for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_VORONOI']
first=True
for f in POSES:
    fn=f'{out}{f:04d}.png'
    if os.path.exists(fn): continue
    q=random.Random(f*7+1); off={}
    k=POSE(f,q,lambda e,d:off.__setitem__(e.name,d))
    for e,b,_,sw,ph in PIECES:
        d=off.get(e.name,(0,0,0)); e.location=(b.x+d[0]+q.uniform(-.006,.006),b.y+d[1],b.z+d[2]+q.uniform(-.006,.006)); base=e.get('b0'); 
        if base is None: base=e.rotation_euler.y; e['b0']=base
        e.rotation_euler.y=base+sw*PIECES_SWAY[0]*math.sin(f*SW[0]+ph)+q.uniform(-.004,.004)
    for h,r_,t_ in HEL: r_.scale.x=abs(math.cos(f*1.9+h.location.x))*.75+.25; t_.scale.z=abs(math.cos(f*2.3))*.7+.3
    for e,r0 in FL: e.scale=(q.choice((-1,1))*q.uniform(.85,1.15),1,q.uniform(.75,1.2))
    for o in LTS: o.data.energy=o['e']*k*q.uniform(.965,1.035)
    for n,v in vor: n.inputs['Scale'].default_value=v*(1+q.uniform(-.01,.01))
    if first: render(fn,W,W*9//16,SP); first=False
    else: s.render.filepath=fn; bpy.ops.render.render(write_still=True)
print('TOTAL',TOTAL)
