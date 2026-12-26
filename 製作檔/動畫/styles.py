import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
a=sys.argv[sys.argv.index('--')+1:]; which,W,SP,out=a[0],int(a[1]),int(a[2]),a[3]
def poly2d(outer,holes,y,mat,ext=.02):
    c=bpy.data.curves.new('cut','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext
    for pts in [outer]+holes:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts): p.co=(q[0],q[1],0,1)
        s.use_cyclic_u=True
    c.materials.append(mat); o=bpy.data.objects.new('cut',c); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); return o
def A():  # colourful funeral-shop stage
    reset(); g=foil(); red=paper('red',(.80,.07,.05)); pink=paper('pink',(.92,.25,.42)); yel=paper('yel',(.96,.68,.10)); teal=paper('teal',(.03,.42,.40)); grn=paper('grn',(.08,.45,.16)); blu=paper('blu',(.05,.22,.55)); sil=foil('silver',(.80,.84,.88),.3); wht=paper('wht',(.92,.88,.80))
    box((0,6.2,4),(22,.05,14),paper('back',(.50,.06,.12),crinkle=.5,scale=2))
    for i in range(9): pleated((-8+i*2,6.0,8.3+.25*(i%2)),1.05,[yel,pink,teal][i%3],n=30)
    pleated((0,5.6,4.6),3.1,yel,n=64,depth=.14); pleated((0,5.35,4.6),1.9,paper('or',(.95,.34,.05)),n=48,depth=.12)
    temple((0,3.6,.35),1.0)
    for k,(y,m,z,am,p) in enumerate([(2.2,teal,.35,.26,1.1),(1.5,blu,.20,.26,1.25),(.9,teal,.06,.28,1.4),(-.9,blu,-.16,.3,1.5),(-1.7,teal,-.36,.32,1.7)]): wave(y,z,-11,11,am,p,m,sil,ph=k*.37)
    boat((-.1,.05,-.08),0,1.08,trim=g,cs=.62); doll((-1.66,.0,.42),math.radians(66),.9); doll((-.98,-.02,.42),math.radians(84),.9); doll((-.30,.02,.42),math.radians(98),.9)
    for x,h,sd,y in((-5.4,4.4,1,1.7),(-3.9,3.4,2,2.6),(5.3,4.5,3,1.7),(4.0,3.5,4,2.6)): palm((x,y,-.1),h,1,[grn,teal,yel],[red,yel],lean=.5 if x<0 else -.5,seed=sd)
    hc={'body':grn,'win':wht,'belly':red,'fringe':[yel,pink,red]}
    heli((-3.5,1.1,5.0),(0,.08,math.radians(18)),.78,hc,rotor=.5); heli((3.6,1.1,5.45),(0,.08,math.radians(196)),.78,{**hc,'body':blu},rotor=-.4)
    for i in range(11):
        x=-5+i; 
        if abs(x)>1.9 or True: rosette((x*1.12,-2.35,-.28+.12*(i%2)),.44,[[pink,wht,yel],[yel,red,g],[wht,pink,red]][i%3])
    fringe((-9,-2.0,7.55),(9,-2.0,7.55),.75,[red,yel,pink,teal],170)
    box((0,-2.0,7.7),(18,.05,.35),g)
    light('AREA',(-4,-7,9),1700,(1,.86,.68),3,(0,2,2.6)); light('AREA',(6,-6,5),620,(1,.55,.6),3,(0,2,2)); light('AREA',(0,2.6,8.2),420,(1,.8,.5),2.5,(0,5.6,4)); light('SPOT',(0,-6,10),3600,(1,.93,.8),.4,(0,1.5,2),.62)
    camera((0,-13.0,3.5),(0,2,2.75),38,(0,0,1.3),4)
def Bn():  # lantern night
    reset(); g=foil(rough=.35); amb=paper('amb',(.98,.46,.12),trans=.75); crm=paper('crm',(.97,.82,.55),trans=.75); rd=paper('rd',(.85,.16,.06),trans=.7)
    dg=[paper('d1',(.03,.12,.08)),paper('d2',(.05,.17,.10)),paper('d3',(.09,.20,.09))]; dt=[paper('dt',(.16,.09,.05)),paper('dt2',(.22,.13,.07))]
    pleated((1.6,13,5.6),4.3,paper('sunp',(1,.30,.04),trans=.8,emit=.10),n=90,depth=.22); light('POINT',(1.6,16.5,5.6),2600,(1,.40,.10),1.5)
    for r in(1.45,2.9,4.3): wire([V((1.6+math.cos(t*.1047)*r,12.7,5.6+math.sin(t*.1047)*r)) for t in range(60)],.03,closed=True)
    hb={'body':amb,'win':crm,'belly':rd}
    heli((-1.5,1.2,4.35),(0,.12,math.radians(24)),1.12,hb,lamp=30,rotor=.6); heli((4.6,5.5,6.2),(0,.1,math.radians(16)),.95,hb,lamp=26,rotor=-.5); heli((-5.6,7.5,7.0),(0,.1,math.radians(20)),.9,hb,lamp=24,rotor=1)
    r=random.Random(5)
    for i,(x,y,h) in enumerate([(-7.5,3,4.4),(-6,5,5),(-4.4,8,4.2),(7.2,2.5,4.8),(5.8,6,4.2),(8.8,7,5.6),(-9.5,8,5.6),(3.4,9,3.6),(-1.8,10,3.2)]): palm((x,y,-.6),h,1,dg,dt,lean=r.uniform(-.7,.7),seed=i+20,rot=r.uniform(0,6))
    wat=paper('wat',(.02,.06,.07),trans=.1,crinkle=.7,scale=2.2,rough=.16); box((0,8,-.62),(40,40,.04),wat)
    for k in range(5): wave(-1.4+k*2.3,-.62+.02*k,-14,14,.16,1.3+.1*k,paper('wv',(.03,.10,.11),rough=.3),foil('dsil',(.5,.4,.28),.35),ph=k*.31,h=.3)
    boat((1.3,.2,-.45),math.radians(-10),1.15,hull=paper('bhl',(.80,.42,.16),trans=.7),canopy=rd,lamp=26,cs=.4); doll((-.1,.42,.08),math.radians(75),.95); light('POINT',(-.7,-.7,1.5),16,(1,.6,.3),.3)
    for i in range(7): x=r.uniform(-7,7); y=r.uniform(2,10); cyl((x,y,-.5),(x,y,-.2),.12,.17,crm); light('POINT',(x,y,-.3),4,(1,.5,.18),.04)
    fog(.007,(1,.7,.45)); light('AREA',(-7,-5,10),700,(.35,.5,.85),6,(0,3,2)); light('AREA',(5,-6,4),40,(1,.6,.35),3,(0,2,3)); camera((-.6,-11.4,2.1),(.2,3,2.95),36,(-1.4,.6,4.2),2.2)
def Cc():  # layered paper-cut light box
    reset(); cols=[(.035,.022,.022),(.20,.035,.022),(.42,.055,.025),(.68,.12,.025),(.90,.26,.04),(.97,.48,.10),(.99,.72,.28)]
    r=random.Random(11); WW,HH=9.2,5.6
    def frond(cx,cz,L,az):
        up=[];dn=[];N=14
        for i in range(N+1):
            t=i/N; px=cx+math.cos(az)*L*t; pz=cz+math.sin(az)*L*t-L*.55*t*t; w=L*.17*math.sin(math.pi*min(1,t*.9+.08)); 
            up.append((px+w*.25,pz+w)); up.append((px+L*.05,pz+w*.12)); dn.append((px+w*.25,pz-w)); dn.append((px+L*.05,pz-w*.12))
        return up+dn[::-1]
    for k,c in enumerate(cols):
        y=k*.62; m=paper(f'L{k}',c,trans=.45 if k else .1,crinkle=.12,scale=3); f=1-k*.085; cx,cz=.55*k*.28,.2+k*.10; hole=[];N=150; ph=r.uniform(0,6)
        for i in range(N):
            t=2*math.pi*i/N; rad=1+.055*math.sin(5*t+ph)+.04*math.sin(9*t+ph*2)+.025*math.sin(17*t); X=7.3*f*math.copysign(abs(math.cos(t))**.8,math.cos(t))*rad; Z=4.0*f*math.copysign(abs(math.sin(t))**.8,math.sin(t))*rad
            if Z<0: Z*=.80
            hole.append((cx+X,cz+Z))
        poly2d([(-13,-8),(13,-8),(13,9),(-13,9)],[hole],y,m)
        base=min(p[1] for p in hole)
        if k<6:
            for q in range(4 if k<4 else 3):
                sg=1 if q%2 else -1; x=cx+sg*f*r.uniform(3.6,6.6); h=(3.6-k*.42)*r.uniform(.7,1.1); z0=base+.1; b=r.uniform(-.25,.25)*h; w=.10*(1-k*.09)
                poly2d([(x-w*1.5,z0-1),(x+w*1.5,z0-1),(x+b*.5+w,z0+h*.55),(x+b+w*.6,z0+h),(x+b-w*.6,z0+h),(x+b*.5-w,z0+h*.55)],[],y+.03,m)
                for a in range(8): poly2d(frond(x+b,z0+h,h*.46,math.radians(-28+a*32)),[],y+.03,m,.008)
            for q in range(46):
                x=cx+r.uniform(-6.8,6.8)*f
                if abs(x-cx)<1.6*f and k>0: continue
                h=r.uniform(.4,1.15)*(1-k*.1); poly2d([(x-.05,base-.6),(x+.05,base-.6),(x+r.uniform(-.25,.25),base+h)],[],y+.03,m,.006)
    y=7*.62; yb=paper('sky',(1,.86,.56),trans=.6,crinkle=.1,emit=.35); box((0,y+1.6,1),(30,.04,20),yb)
    disc=lambda x,z,rr:[(x+math.cos(i*.0785)*rr,z+math.sin(i*.0785)*rr) for i in range(80)]
    poly2d(disc(1.3,1.55,1.75),[],y+.6,paper('sunC',(1,.33,.05),trans=.5,crinkle=.1,emit=.5))
    # distant stepped temple
    tm=paper('L4',cols[4]); st=[]
    for i,(w,h) in enumerate([(1.9,.25),(1.5,.3),(1.1,.32),(.75,.34),(.42,.4),(.16,.45)]):
        z=-1.45+sum(q[1] for q in [(1.9,.25),(1.5,.3),(1.1,.32),(.75,.34),(.42,.4),(.16,.45)][:i]); poly2d([(1.3-w,z),(1.3+w,z),(1.3+w*.86,z+h),(1.3-w*.86,z+h)],[],y-.25,paper('tmp',(.62,.10,.03)))
    # winding river
    rv=paper('riv',(1,.80,.40),trans=.5,crinkle=.1,emit=.5); L=[];Q=[]
    for i in range(40):
        t=i/39; z=-3.9+2.75*t; c=1.2*math.sin(t*6.2)*(1-t)*.9+1.2*t; w=1.5*(1-t)**1.6+.06; L.append((c-w,z)); Q.append((c+w,z))
    poly2d(L+Q[::-1],[],.42,rv,.01)
    ink=paper('L0',cols[0]); bx,bz=-.05,-2.35
    poly2d([(bx-.75,bz+.2),(bx+.7,bz+.2),(bx+.55,bz),(bx-.5,bz)],[],.3,ink); poly2d([(bx-.12,bz+.52),(bx+.55,bz+.52),(bx+.5,bz+.6),(bx-.06,bz+.6)],[],.3,ink)
    for x in(-.05,.46): poly2d([(bx+x-.015,bz+.2),(bx+x+.015,bz+.2),(bx+x+.015,bz+.55),(bx+x-.015,bz+.55)],[],.3,ink)
    poly2d(disc(bx-.42,bz+.52,.07),[],.3,ink); poly2d([(bx-.52,bz+.2),(bx-.32,bz+.2),(bx-.36,bz+.47),(bx-.48,bz+.47)],[],.3,ink)
    for hx,hz,s,yy in((.4,2.15,1.15,3.7),(2.3,2.35,.75,4.2),(-1.35,2.35,.7,4.0)):
        P=lambda q:[(hx+a*s,hz+b*s) for a,b in q]
        poly2d(P([(-.5,0),(-.46,.12),(-.3,.21),(.08,.21),(.28,.1),(1.05,.13),(1.14,.32),(1.22,.32),(1.18,.05),(.3,-.06),(.12,-.16),(-.32,-.16)]),[],yy,ink)
        poly2d(P([(-1.05,.34),(.95,.36),(.95,.385),(-1.05,.365)]),[],yy,ink); poly2d(P([(-.12,.2),(-.06,.2),(-.06,.36),(-.12,.36)]),[],yy,ink); poly2d(P([(-.42,-.27),(.24,-.27),(.24,-.245),(-.42,-.245)]),[],yy,ink)
        for x in(-.24,.06): poly2d(P([(x,-.14),(x+.03,-.14),(x+.03,-.26),(x,-.26)]),[],yy,ink)
    for k in range(6): light('AREA',(0,k*.62+.35,8.5),170,(1,.62,.32),8,(0,k*.62+.35,0)).data.shape='RECTANGLE'; 
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.data.size=14; o.data.size_y=.25
    light('AREA',(1,6.6,2),900,(1,.72,.38),6,(0,0,.5)); light('AREA',(-6,-8,7),900,(1,.85,.7),3,(0,0,0)); camera((0,-13.2,.3),(.25,2,.0),42,(0,1.2,0),8)
FR={}
def D():  # white and gold joss paper burning
    reset(); cen=(-.2,.6,1.2); b=lambda rr:(cen,rr,1.7); wh=paper('wh',(.92,.87,.76),trans=.45,burn=((.75,-.1,2.95),.72,1.5)); wh2=paper('wh2',(.86,.76,.56),trans=.45,burn=((.75,-.1,2.95),.86,1.5)); g=foil('gold',(.95,.62,.2),.35)
    heli((-.55,.5,2.75),(.03,.16,math.radians(20)),1.25,{'body':wh,'win':wh2,'belly':wh2},rotor=.45)
    pw=[paper(f'pw{i}',(.90,.84,.70),trans=.45,burn=((x,4.2,1.2),2.6,2.0)) for i,x in enumerate((-4.6,4.9))]
    for i,(x,y,h) in enumerate([(-4.7,3.4,4.2),(5.0,3.6,4.4)]): palm((x,y,-.6),h,1,[pw[i]],[paper('tw',(.75,.62,.40)),paper('tw2',(.55,.38,.2))],seed=i+4,lean=.5-i)
    plain=[paper('pp',(.88,.82,.70)),paper('pp2',(.80,.66,.42))]
    for i,(x,y,h) in enumerate([(-7.4,6.5,4.8),(7.6,6.5,4.6),(-2.6,8,3.9),(2.8,8.5,4.1)]): palm((x,y,-.6),h,1,plain,[paper('tw',(1,1,1))],seed=i+9,lean=.4)
    f=[paper('f1',(.80,.035,.004),trans=.5,emit=.55),paper('f2',(1,.17,.006),trans=.5,emit=.95),paper('f3',(1,.52,.05),trans=.5,emit=1.7)]; r=random.Random(2)
    FR['f0']=len(bpy.data.objects)
    for i in range(46): x=r.uniform(-9,9); y=r.uniform(2.4,8); lx=min((-5,0,5),key=lambda v:abs(v-x)); y=(4.9 if abs(x-lx)<1.5 and y<4.9 else y); flame((x,y,-.72),r.uniform(.7,1.9)*(1 if abs(x)>1.8 else .7),f,seed=i,rot=r.uniform(-.4,.4))
    for x,y,z,h in((.30,-.42,2.98,.62),(.68,-.30,2.95,.85),(1.05,-.12,2.90,.6),(1.42,.1,2.92,.42)): flame((x,y,z),h,f,seed=int(x*10))
    js=[paper('js',(.90,.72,.36)),g,plain[0]]
    for i in range(150):
        e=empty((r.uniform(-7,7),r.uniform(-2.2,6),-.66+r.uniform(0,.12)),(r.uniform(-.25,.25),r.uniform(-.25,.25),r.uniform(0,6))); q=r.uniform(.2,.34); mesh('joss',[V((-q,-q*.7,0)),V((q,-q*.7,.03)),V((q,q*.7,0)),V((-q,q*.7,.05))],[(0,1,2,3)],js[i%3],parent=e); 
        if i%3==0: mesh('sq',[V((-q*.45,-q*.4,.035)),V((q*.45,-q*.4,.045)),V((q*.45,q*.4,.035)),V((-q*.45,q*.4,.05))],[(0,1,2,3)],g,parent=e)
    box((0,6,-.75),(40,30,.05),paper('ash',(.035,.03,.028),crinkle=.6,scale=3))
    FR['sp']=sparks(420,((-8,8),(-3,7),(0,8.5)),glow('sp',(1,.22,.02),9),(.008,.03)); FR['as']=sparks(160,((-8,8),(-3,6),(0,8.5)),paper('ashf',(.05,.045,.04)),(.02,.07),9)
    fog(.009,(1,.6,.35)); 
    for x in(-5,0,5): light('POINT',(x,3.2,.5),420,(1,.36,.09),.5)
    light('AREA',(-5,-7,8),420,(.62,.70,1),4,(0,1,2.5)); light('POINT',(.2,.5,2.8),30,(1,.5,.2),.2); camera((-.5,-10.4,1.9),(.35,2,2.2),36,(-.6,0,2.8),2.4)
{'A':A,'B':Bn,'C':Cc,'D':D}[which]()
if len(a)>4:   # stop-motion test: every pose is re-posed by hand, so nothing moves smoothly
    f0,f1,tot=int(a[4]),int(a[5]),int(a[6]); O=bpy.data.objects; H=[o for o in O if o.name.startswith('E') and o.children and any(c.name.startswith('ROTOR') for c in o.children)][0]; rot=[o for o in O if o.name.startswith('ROTOR')][0]
    fl=[o for o in O if o.type=='EMPTY' and any(c.name.startswith('fl') for c in o.children)]; small=[o for o in fl if o.location.z>1]; lamps=[o for o in O if o.type=='LIGHT' and o.data.type=='POINT']; base={o.name:(o.location.copy(),o.rotation_euler.copy()) for o in O}; le={o.name:o.data.energy for o in lamps}
    burn=[(m,m.node_tree.nodes['BURN'],m.node_tree.nodes['BURN'].inputs[1].default_value) for m in bpy.data.materials if m.use_nodes and 'BURN' in m.node_tree.nodes]
    vor=[(n,n.inputs['Scale'].default_value) for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_VORONOI']
    first=True
    for f in range(f0,f1):
        q=random.Random(1000+f); u=f/(tot-1); j=lambda k:q.uniform(-k,k); g=max(0,(u-.12)/.88)
        b,rr=base[H.name]; H.location=b+V((.10*math.sin(f*.42)+j(.012),j(.01),.05*math.sin(f*.3)+j(.012)-.22*g*g)); H.rotation_euler=(rr.x+j(.012),rr.y+.05*math.sin(f*.42)+j(.012)+.10*g*g,rr.z+j(.015)); rot.rotation_euler.z=.45+f*.62+j(.05)
        for m,n,v in burn: n.inputs[1].default_value=(v-1.5+g*3.3) if m.name.startswith('wh') else (v-1.6+g*2.6)
        for o in fl: o.scale=(q.choice((-1,1))*q.uniform(.85,1.1),1,q.uniform(.8,1.2)); o.rotation_euler.y=j(.07)
        for i,o in enumerate(small):
            b=base[o.name][0]; k=min(1,max(0,(g-.10*i)*7)); o.scale=tuple(c*max(.001,k) for c in o.scale); o.location=b+V((-1.15*g*(i<2)+.5*g*(i>1),0,-.12*g))
        for n in ('sp','as'): FR[n].location=V((j(.25),j(.1),((f*.23)%2.2)-1.1))
        for o in lamps: o.data.energy=le[o.name]*q.uniform(.78,1.2)
        for n,v in vor: n.inputs['Scale'].default_value=v*(1+j(.012))
        if first: render(f'{out}{f:03d}.png',W,W*9//16,SP); first=False
        else: bpy.context.scene.render.filepath=f'{out}{f:03d}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
render(out,W,W*9//16,SP,exposure={'A':.1,'B':.3,'C':0,'D':0}[which])
