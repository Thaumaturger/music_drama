import bpy,math,random,sys
from mathutils import Vector as V, Matrix, noise
R=random.Random(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear()
M={}
def _link(o): bpy.context.scene.collection.objects.link(o); return o
def paper(name,col,trans=.35,crinkle=.35,scale=5,emit=0,rough=.85,burn=None):
    if name in M: return M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    out=n.new('ShaderNodeOutputMaterial'); tc=n.new('ShaderNodeTexCoord'); 
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale*.6; nz.inputs['Detail'].default_value=3
    l.new(tc.outputs['Object'],nz.inputs['Vector'])
    mixv=n.new('ShaderNodeMix'); mixv.data_type='VECTOR'; mixv.inputs['Factor'].default_value=.18
    l.new(tc.outputs['Object'],mixv.inputs[4]); l.new(nz.outputs['Color'],mixv.inputs[5])
    vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=scale; l.new(mixv.outputs[1],vo.inputs['Vector'])
    fb=n.new('ShaderNodeTexNoise'); fb.inputs['Scale'].default_value=scale*22; fb.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],fb.inputs['Vector'])
    b1=n.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=crinkle; b1.inputs['Distance'].default_value=.12; l.new(vo.outputs['Distance'],b1.inputs['Height'])
    b2=n.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.18; b2.inputs['Distance'].default_value=.02; l.new(fb.outputs['Fac'],b2.inputs['Height']); l.new(b1.outputs['Normal'],b2.inputs['Normal'])
    cr=n.new('ShaderNodeValToRGB'); c=V(col); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.72
    cr.color_ramp.elements[0].color=(*(c*.72),1); cr.color_ramp.elements[1].color=(*[min(1,x*1.12) for x in c],1); l.new(fb.outputs['Fac'],cr.inputs['Fac'])
    p=n.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.2
    l.new(cr.outputs[0],p.inputs['Base Color']); l.new(b2.outputs[0],p.inputs['Normal'])
    if emit: l.new(cr.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    t=n.new('ShaderNodeBsdfTranslucent'); l.new(cr.outputs[0],t.inputs['Color']); l.new(b2.outputs[0],t.inputs['Normal'])
    mx=n.new('ShaderNodeMixShader'); mx.inputs[0].default_value=trans; l.new(p.outputs[0],mx.inputs[1]); l.new(t.outputs[0],mx.inputs[2]); last=mx.outputs[0]
    if burn is not None:
        # burn=(center, radius, noise amount): paper inside the noisy radius is gone, the rim glows then chars
        g=n.new('ShaderNodeNewGeometry'); d=n.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=burn[0]; l.new(g.outputs['Position'],d.inputs[0])
        bn=n.new('ShaderNodeTexNoise'); bn.inputs['Scale'].default_value=2.6; bn.inputs['Detail'].default_value=8; bn.inputs['Roughness'].default_value=.62; l.new(g.outputs['Position'],bn.inputs['Vector'])
        ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=burn[2]; l.new(bn.outputs['Fac'],ma.inputs[0]); l.new(d.outputs['Value'],ma.inputs[2])
        s=n.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.name='BURN'; s.inputs[1].default_value=burn[1]+burn[2]*.5; l.new(ma.outputs[0],s.inputs[0])
        def ramp(a,b):
            r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=a; r.inputs[2].default_value=b; l.new(s.outputs[0],r.inputs[0]); return r.outputs[0]
        ch=n.new('ShaderNodeBsdfDiffuse'); ch.inputs[0].default_value=(.012,.009,.007,1)
        m1=n.new('ShaderNodeMixShader'); l.new(ramp(.05,.42),m1.inputs[0]); l.new(ch.outputs[0],m1.inputs[1]); l.new(last,m1.inputs[2])
        e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.12,.006,1); e.inputs[1].default_value=4.5
        m2=n.new('ShaderNodeMixShader'); l.new(ramp(.018,.05),m2.inputs[0]); l.new(e.outputs[0],m2.inputs[1]); l.new(m1.outputs[0],m2.inputs[2])
        tr=n.new('ShaderNodeBsdfTransparent'); m3=n.new('ShaderNodeMixShader'); l.new(ramp(-.004,.004),m3.inputs[0]); l.new(tr.outputs[0],m3.inputs[1]); l.new(m2.outputs[0],m3.inputs[2]); last=m3.outputs[0]
    l.new(last,out.inputs[0]); M[name]=m; return m
def foil(name='gold',col=(.95,.62,.18),rough=.28):
    if name in M: return M[name]
    m=paper(name,col,trans=0,crinkle=.55,scale=9,rough=rough); p=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]; p.inputs['Metallic'].default_value=.9; return m
def bamboo():
    if 'bamboo' in M: return M['bamboo']
    return paper('bamboo',(.62,.40,.17),trans=0,crinkle=.1,scale=14,rough=.5)
def glow(name,col,s):
    if name in M: return M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=s; m.node_tree.links.new(e.outputs[0],o.inputs[0]); M[name]=m; return m
def mesh(name,vs,fs,mats,idx=None,parent=None,smooth=False,thick=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    if idx: 
        for p,i in zip(me.polygons,idx): p.material_index=i
    if smooth:
        for p in me.polygons: p.use_smooth=True
    o=_link(bpy.data.objects.new(name,me)); o.parent=parent
    if thick: s=o.modifiers.new('t','SOLIDIFY'); s.thickness=thick
    return o
def wire(pts,r=.018,mat=None,closed=False,parent=None,bend=False):
    c=bpy.data.curves.new('wire','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2
    s=c.splines.new('NURBS' if bend else 'POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1); p.radius=R.uniform(.85,1.15)
    if bend: s.order_u=3; s.use_endpoint_u=not closed
    s.use_cyclic_u=closed; c.materials.append(mat or bamboo()); o=_link(bpy.data.objects.new('wire',c)); o.parent=parent; return o
def tie(p,ax=(1,0,0),r=.04,l=.09,parent=None,mat=None):
    a=V(ax).normalized(); q=a.to_track_quat('Z','Y').to_matrix(); vs=[];fs=[];n=8
    for k in (0,1):
        for i in range(n): t=2*math.pi*i/n; vs.append(V(p)+q@V((math.cos(t)*r,math.sin(t)*r,(k-.5)*l)))
    fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return mesh('tie',vs,fs,mat or paper('cotton',(.85,.8,.68)),parent=parent)
def empty(loc=(0,0,0),rot=(0,0,0),s=1):
    o=_link(bpy.data.objects.new('E',None)); o.location=loc; o.rotation_euler=rot; o.scale=(s,)*3; return o
def loft(rings,mats,pick=None,parent=None,sag=.975,sub=3):
    """paper skin over ribs: extra rings between ribs are pulled in, like tissue stretched on a frame"""
    rr=[];seg=[]
    for i in range(len(rings)-1):
        for k in range(sub):
            t=k/sub; a=rings[i];b=rings[i+1]; ring=[V(p).lerp(V(q),t) for p,q in zip(a,b)]; c=sum(ring,V())/len(ring)
            f=1-(1-sag)*math.sin(math.pi*t); rr.append([c+(p-c)*f for p in ring]); seg.append(i)
    rr.append([V(p) for p in rings[-1]]); n=len(rings[0]); vs=[p for r in rr for p in r]; fs=[];idx=[]
    for i in range(len(rr)-1):
        for j in range(n):
            fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); idx.append(pick(seg[i],j,n) if pick else 0)
    return mesh('skin',vs,fs,mats,idx,parent)
def oval(x,z,w,h,n=16,p=2.6):
    o=[]
    for i in range(n):
        t=2*math.pi*(i+.5)/n; c,s=math.cos(t),math.sin(t); o.append(V((x,math.copysign(abs(c)**(2/p),c)*w,z+math.copysign(abs(s)**(2/p),s)*h)))
    return o
def fringe(a,b,length,mats,n=40,parent=None,out=(0,0,0)):
    a,b=V(a),V(b); vs=[];fs=[];idx=[];w=(b-a)/n
    for i in range(n):
        p=a+w*i; L=length*R.uniform(.85,1.1); k=len(vs); sw=V((R.uniform(-.03,.03),R.uniform(-.05,.05),0))
        for t in (0,.35,.7,1):
            d=V((0,0,-L*t))+V(out)*t*t+sw*t*t; vs+= [p+d,p+w*.82+d]
        for q in range(3): fs.append((k+q*2,k+q*2+1,k+q*2+3,k+q*2+2)); idx.append(i%len(mats))
    return mesh('fringe',vs,fs,mats,idx,parent)
def rosette(p,r,mats,parent=None,layers=3,n=14,rot=(0,0,0)):
    e=empty(p,rot); e.parent=parent
    for L in range(layers):
        rr=r*(1-L*.27); vs=[V((0,-.03*L,0))];fs=[]
        for i in range(n*2):
            t=math.pi*i/n+L*.2; q=rr*(1 if i%2 else .72); vs.append(V((math.cos(t)*q,-.05*L-(.10 if i%2 else .02)*r*2,math.sin(t)*q)))
        fs=[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)]; mesh('ros',vs,fs,mats[L%len(mats)],parent=e)
    return e
def pleated(p,r,mat,parent=None,n=72,r0=.0,depth=.12,rot=(0,0,0)):
    e=empty(p,rot); e.parent=parent; vs=[];fs=[]; rings=5
    for k in range(rings+1):
        q=r0+(r-r0)*k/rings
        for i in range(2*n):
            t=math.pi*i/n; vs.append(V((math.cos(t)*q,(depth if i%2 else -depth)*q/r,math.sin(t)*q)))
    m=2*n
    for k in range(rings):
        for i in range(m): fs.append((k*m+i,k*m+(i+1)%m,(k+1)*m+(i+1)%m,(k+1)*m+i))
    mesh('sun',vs,fs,mat,parent=e); return e
def heli(loc,rot=(0,0,0),s=1,c=None,frame_only=0,threads=True,lamp=0,rotor=0,skin=True,trim=None):
    c=c or {}; body=c.get('body') or paper('hgreen',(.10,.30,.17)); win=c.get('win') or paper('hwin',(.75,.86,.80),trans=.6); belly=c.get('belly') or paper('hbelly',(.75,.12,.07)); g=trim or foil()
    e=empty(loc,rot,s)
    S=[(-1.62,-.10,.07,.07),(-1.45,-.08,.30,.26),(-1.05,0,.47,.45),(-.45,.05,.54,.56),(.2,.05,.54,.56),(.72,.10,.42,.42),(1.05,.2,.19,.2),(1.9,.27,.13,.13),(2.9,.36,.075,.075)]
    rings=[oval(*q) for q in S]
    def pick(i,j,n):
        up=1<=j<=6
        if i in(1,2) and up: return 1
        if i==3 and j in(0,7): return 1
        if n//2+1<=j<=n-2 and i<6: return 2
        return 0
    if skin: loft(rings,[body,win,belly],pick,e)
    for i,q in enumerate(rings):
        wire([V((v.x,v.y*1.01,v.z)) for v in q],.016,closed=True,parent=e)
        if skin and i in(2,3,4,5,6,7):
            a=[V((v.x-.035,v.y*1.03,(v.z-S[i][1])*1.03+S[i][1])) for v in q]; b=[V((v.x+.07,0,0)) if 0 else V((v.x+.07,v.y,v.z)) for v in a]; n=len(a)
            mesh('trim',a+b,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],g,parent=e)
    for j in (1,6,9,14):
        wire([r[j] for r in rings],.017,parent=e)
        for r in rings[1:7]: tie(r[j],(1,0,0),parent=e)
    fin=[V((2.62,0,.36)),V((3.02,0,1.05)),V((3.25,0,1.05)),V((3.0,0,.30))]
    if skin: mesh('fin',fin,[(0,1,2,3)],belly,parent=e,thick=.01)
    wire(fin,.018,closed=True,parent=e)
    if skin: mesh('stab',[V((2.3,-.55,.33)),V((2.6,-.55,.33)),V((2.65,.55,.33)),V((2.3,.55,.33))],[(0,1,2,3)],g,parent=e,thick=.01)
    for y in (-.5,.5):
        wire([V((-1.35,y,-.78)),V((-1.2,y,-.88)),V((-.3,y,-.9)),V((.75,y,-.9))],.026,parent=e,bend=True)
        for x in (-.75,.3): wire([V((x,y*.7,-.42)),V((x,y,-.9))],.02,parent=e); tie((x,y,-.9),(1,0,0),.05,.12,parent=e)
    wire([V((-.1,0,.5)),V((-.1,0,1.02))],.045,parent=e)
    rt=empty((-.1,0,1.02),(0,.04,rotor)); rt.parent=e; rt.name='ROTOR'
    for sg in (-1,1):
        wire([V((0,0,0)),V((sg*2.5,0,-.05))],.022,parent=rt); mesh('blade',[V((sg*.3,-.03,.02)),V((sg*2.5,-.03,-.03)),V((sg*2.5,.24,-.05)),V((sg*.3,.2,0))],[(0,1,2,3)],[g if c.get('goldblade') else body],parent=rt,thick=.008)
    tr=empty((3.12,-.06,.95),(0,.6,0)); tr.parent=e; wire([V((0,0,-.36)),V((0,0,.36))],.02,parent=tr); mesh('tb',[V((-.05,0,-.36)),V((.05,0,-.36)),V((.05,0,.36)),V((-.05,0,.36))],[(0,1,2,3)],g,parent=tr)
    if skin and c.get('fringe'):
        for y in(-.42,.42): fringe((-1.0,y,-.33),(.6,y,-.33),.34,c['fringe'],34,parent=e)
    if threads:
        for x in(-.9,.8): wire([V((x,0,.5)),V((x*.6,0,9))],.0045,paper('thread',(.8,.75,.65)),parent=e)
    if lamp:
        L=bpy.data.lights.new('in','POINT'); L.energy=lamp; L.color=(1,.62,.28); L.shadow_soft_size=.18; o=_link(bpy.data.objects.new('in',L)); o.parent=e; o.location=(-.3,0,.05)
    return e
def palm(loc,h=4,s=1,greens=None,trunk=None,n=10,lean=.4,rot=0,seed=1):
    r=random.Random(seed); greens=greens or [paper('p1',(.05,.30,.13)),paper('p2',(.12,.42,.15)),paper('p3',(.33,.50,.12))]; trunk=trunk or [paper('t1',(.42,.22,.09)),paper('t2',(.62,.38,.15))]
    e=empty(loc,(0,0,rot),s); K=16; pt=lambda t:V((lean*t*t*h*.3,0,h*t))
    for k in range(K):
        a,b=pt(k/K),pt((k+1.25)/K); ra=.15-.05*k/K; vs=[];m=10
        for q,rad in((a,ra*.75),(b,ra*1.25)):
            for i in range(m): t=2*math.pi*i/m; vs.append(q+V((math.cos(t)*rad,math.sin(t)*rad,0)))
        mesh('tr',vs,[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],trunk[k%len(trunk)],parent=e)
    top=pt(1)
    for f in range(n):
        az=2*math.pi*f/n+r.uniform(-.2,.2); L=r.uniform(1.5,2.0)*h/4; up=r.uniform(.25,.85); d=V((math.cos(az),math.sin(az),0)); side=V((-d.y,d.x,0))
        sp=lambda t:top+d*L*t*(1-.12*t)+V((0,0,L*(up*t-(.62+up*.75)*t*t)))
        wire([sp(i/8) for i in range(9)],.014,parent=e); vs=[];fs=[];N=22
        for sg in(-1,1):
            for i in range(N):
                t=.1+.88*i/N; w=L*.34*math.sin(math.pi*min(1,t*.86+.12))**.8*r.uniform(.85,1.1); a,b=sp(t),sp(t+.034); tip=sp(min(1,t+.12))+side*sg*w+V((0,0,-w*.55)); k=len(vs); mid=(a+b)/2+(tip-(a+b)/2)*.5+V((0,0,w*.12))
                vs+=[a,b,mid+d*.03,mid-d*.03,tip]; fs+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
        mesh('frond',vs,fs,greens[f%len(greens)],parent=e)
    return e
def boat(loc,rot=0,s=1,hull=None,deck=None,trim=None,canopy=None,lamp=0,cs=0):
    e=empty(loc,(0,0,rot),s); hull=hull or paper('bh',(.12,.26,.20)); deck=deck or paper('bd',(.72,.50,.25)); g=trim or foil()
    S=[(-2.0,.62,.05),(-1.6,.56,.32),(-.8,.5,.52),(.4,.46,.56),(1.6,.46,.5)]; P=[[V((x,-w,z)),V((x,-w*.72,.0)),V((x,w*.72,.0)),V((x,w,z))] for x,z,w in S]
    vs=[p for r in P for p in r]; fs=[]
    for i in range(len(P)-1):
        for j in range(3): fs.append((i*4+j,i*4+j+1,i*4+j+5,i*4+j+4))
    fs.append((16,17,18,19)); mesh('hull',vs,fs,hull,parent=e,thick=.012)
    dv=[V((p[0].x,p[0].y*.96,p[0].z-.09)) for p in P]+[V((p[3].x,p[3].y*.96,p[3].z-.09)) for p in P]; mesh('deck',dv,[(i,i+1,i+6,i+5) for i in range(4)],deck,parent=e)
    for j in(0,3):
        wire([p[j]+V((0,0,.02)) for p in P],.026,parent=e)
        a=[p[j] for p in P]; b=[q+V((0,(-.015 if j==0 else .015),-.1)) for q in a]; mesh('gt',a+b,[(i,i+1,i+6,i+5) for i in range(4)],g,parent=e,thick=.006)
    can=canopy or paper('bc',(.62,.13,.07)); X=(-.35+cs,.95+cs)
    for x in X:
        for y in(-.42,.42): wire([V((x,y,.4)),V((x,y,1.45))],.022,parent=e); tie((x,y,1.42),(0,0,1),.045,.1,parent=e)
    vs=[];n=10
    for x in(-.6+cs,1.2+cs):
        for i in range(n+1): t=i/n; vs.append(V((x,-.58+1.16*t,1.42+.2*math.sin(math.pi*t))))
    mesh('can',vs,[(i,i+1,n+2+i,n+1+i) for i in range(n)],can,parent=e,thick=.01)
    for y in(-.58,.58): fringe((-.6+cs,y,1.42),(1.2+cs,y,1.42),.17,[g,can],34,parent=e)
    if lamp:
        L=bpy.data.lights.new('in','POINT'); L.energy=lamp; L.color=(1,.6,.25); L.shadow_soft_size=.1; o=_link(bpy.data.objects.new('in',L)); o.parent=e; o.location=(.3+cs,0,1.15)
    return e
def cyl(p0,p1,r0,r1,mat,parent=None,n=14,cap=True):
    p0,p1=V(p0),V(p1); q=(p1-p0).to_track_quat('Z','Y').to_matrix(); vs=[]
    for p,r in((p0,r0),(p1,r1)):
        for i in range(n): t=2*math.pi*i/n; vs.append(p+q@V((math.cos(t)*r,math.sin(t)*r,0)))
    fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    if cap: fs+=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    return mesh('cyl',vs,fs,mat,parent=parent)
def ball(p,r,mat,parent=None,sc=(1,1,1),half=False,n=20):
    vs=[];fs=[];K=12; K2=K//2 if half else K
    for k in range(K2+1):
        a=math.pi*k/K
        for i in range(n): t=2*math.pi*i/n; vs.append(V(p)+V((math.sin(a)*math.cos(t)*r*sc[0],math.sin(a)*math.sin(t)*r*sc[1],math.cos(a)*r*sc[2])))
    for k in range(K2):
        for i in range(n): fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    return mesh('ball',vs,fs,mat,parent=parent,smooth=True)
def doll(loc,rot=0,s=1,coat=None,helmet=True,lead=False):
    """generic paper figure: painted white face, dot eyes, rouge cheeks"""
    e=empty(loc,(0,0,rot),s); coat=coat or paper('coat',(.20,.27,.11)); sk=paper('face',(.93,.88,.80),trans=.15,crinkle=.08); ink=paper('ink',(.01,.01,.012),trans=0,crinkle=0); red=paper('rouge',(.85,.10,.08),trans=0,crinkle=0); g=foil()
    for y in(-.11,.11): cyl((0,y,0),(0,y,.62),.105,.12,coat,e); cyl((-.05,y,0),(-.05,y,.1),.13,.12,ink,e)
    cyl((0,0,.55),(0,0,1.22),.29,.2,coat,e); cyl((0,0,.66),(0,0,.74),.292,.285,g,e)
    for y,zz in((-1,.0),(1,.0)):
        cyl((0,y*.2,1.16),(-.06,y*.36,.72),.085,.1,coat,e); ball((-.07,y*.37,.67),.065,sk,e)
    ball((0,0,1.47),.27,sk,e,(.92,1,1.05))
    for y in(-.1,.1):
        ball((-.243,y,1.5),.026,ink,e); ball((-.222,y*1.5,1.40),.045,red,e,(.35,1,1)); wire([V((-.25,y*.55,1.575)),V((-.235,y*1.5,1.565))],.008,ink,parent=e)
    ball((-.25,0,1.37),.028,red,e,(.5,1.2,.6))
    if helmet:
        ball((0,0,1.55),.315,coat,e,(1,1,.92),half=True); cyl((0,0,1.535),(0,0,1.56),.345,.32,coat,e,cap=False); cyl((0,0,1.575),(0,0,1.62),.318,.306,g,e,cap=False)
    for z in(.88,1.02): ball((-.255+.05*(z-.88),0,z),.022,g,e)
    return e
def temple(loc,s=1,walls=None,roof=None,lamp=0,rot=0,tiers=4):
    e=empty(loc,(0,0,rot),s); g=foil(); walls=walls or [paper('w1',(.80,.12,.10)),paper('w2',(.92,.55,.12)),paper('w3',(.80,.20,.36))]; roof=roof or paper('rf',(.03,.32,.30)); W=2.6;z=0
    for k in range(3): h=.2; b=W+.9-k*.3; box((0,0,z+h/2),(b,b*.6,h),[foil(),walls[0],walls[1]][k],e); z+=h
    for k in range(tiers):
        w=W*(1-.21*k); d=w*.55; h=1.0*(1-.12*k); box((0,0,z+h/2),(w,d,h),walls[k%3],e)
        for x in(-w/2,w/2):
            for y in(-d/2,d/2): wire([V((x,y,z)),V((x,y,z+h))],.03,parent=e)
        nw=5-k if k<3 else 2
        for i in range(nw):
            x=-w/2+w*(i+.5)/nw; a=w/nw*.62
            mesh('door',[V((x-a/2,-d/2-.012,z+.1)),V((x+a/2,-d/2-.012,z+.1)),V((x+a/2,-d/2-.012,z+h*.72)),V((x,-d/2-.012,z+h*.88)),V((x-a/2,-d/2-.012,z+h*.72))],[(0,1,2,3,4)],glow('lit',(1,.55,.16),2.4) if lamp else g,parent=e); wire([V((x-a/2,-d/2-.02,z+.1)),V((x-a/2,-d/2-.02,z+h*.72)),V((x,-d/2-.02,z+h*.88)),V((x+a/2,-d/2-.02,z+h*.72)),V((x+a/2,-d/2-.02,z+.1))],.014,g,parent=e)
        z+=h; o=.42; rw=w/2+o; rd=d/2+o*.8; lift=.24; N=14; vs=[];fs=[]
        for sg in(-1,1):
            b=len(vs)
            for i in range(N+1): t=2*i/N-1; vs+=[V((t*rw,sg*rd,z+lift*abs(t)**3)),V((t*w*.42,sg*.06,z+.36))]
            fs+=[(b+2*i,b+2*i+2,b+2*i+3,b+2*i+1) for i in range(N)]
            wire([vs[b+2*i]+V((0,0,.01)) for i in range(N+1)],.028,g,parent=e)
            if sg<0: fringe((-rw*.8,-rd,z+.02),(rw*.8,-rd,z+.02),.17,[g,walls[(k+1)%3]],int(46*w/W),parent=e)
        for sg in(-1,1):
            b=len(vs); vs+=[V((sg*rw,-rd,z+lift)),V((sg*rw,rd,z+lift)),V((sg*w*.42,.06,z+.36)),V((sg*w*.42,-.06,z+.36))]; fs.append((b,b+1,b+2,b+3))
        mesh('roof',vs,fs,roof,parent=e); z+=.22
    wire([V((0,0,z)),V((0,0,z+.7))],.03,g,parent=e); ball((0,0,z+.45),.12,g,e); return e
def box(c,d,mat,parent=None):
    c=V(c); x,y,z=[q/2 for q in d]; vs=[c+V((a*x,b*y,k*z)) for a in(-1,1) for b in(-1,1) for k in(-1,1)]
    return mesh('box',vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,parent=parent)
def wave(y,z,x0,x1,amp,per,mat,edge=None,ph=0,h=1.2,parent=None):
    N=int((x1-x0)/per*12); top=[];
    for i in range(N+1):
        x=x0+(x1-x0)*i/N; u=((x/per+ph)%1); top.append(V((x,y,z+amp*(abs(math.sin(math.pi*u)))**.8)))
    vs=top+[V((p.x,p.y,z-h)) for p in top]; n=N+1
    mesh('wave',vs,[(i,i+1,n+i+1,n+i) for i in range(N)],mat,parent=parent,thick=.012)
    if edge:
        a=[p+V((0,-.012,0)) for p in top]; b=[p-V((0,.0,.055)) for p in a]; mesh('we',a+b,[(i,i+1,n+i+1,n+i) for i in range(N)],edge,parent=parent)
def flame(loc,h,mats,s=1,seed=0,rot=0):
    r=random.Random(seed); e=empty(loc,(0,0,rot),s)
    for k,m in enumerate(mats):
        H=h*(1-.24*k); w=H*.36; y=-.05*k; N=16; L=[];Rr=[]
        for i in range(N+1):
            t=i/N; half=w*(math.sin(math.pi*min(1,(t*.93+.03)))**.8)*(1-t)**.55; c=w*.35*math.sin(t*5+seed+k)*t; L.append(V((c-half,y+.12*math.sin(t*4+seed),H*t))); Rr.append(V((c+half,y+.12*math.sin(t*4+seed),H*t)))
        n=N+1; mesh('fl',L+Rr,[(i,n+i,n+i+1,i+1) for i in range(N)],m,parent=e)
    return e
def sparks(n,bx,mat,size=(.012,.04),seed=3):
    r=random.Random(seed); vs=[];fs=[]
    for _ in range(n):
        p=V([r.uniform(*q) for q in bx]); a=r.uniform(*size); k=len(vs); u=V([r.uniform(-1,1) for _ in'xyz']).normalized()*a; w=u.orthogonal().normalized()*a*r.uniform(.4,1); vs+=[p-u,p-w,p+u,p+w]; fs.append((k,k+1,k+2,k+3))
    return mesh('sparks',vs,fs,mat)
def light(kind,loc,e,col=(1,1,1),size=1,target=None,spot=None):
    L=bpy.data.lights.new(kind,kind); L.energy=e; L.color=col
    if kind=='AREA': L.size=size
    elif kind!='SUN': L.shadow_soft_size=size
    if spot: L.spot_size=spot; L.spot_blend=.7
    o=_link(bpy.data.objects.new(kind,L)); o.location=loc
    if target is not None: o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def fog(d,col=(1,.8,.6),box_=(40,40,20),c=(0,8,6)):
    m=bpy.data.materials.new('fog'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); o=n.new('ShaderNodeOutputMaterial'); v=n.new('ShaderNodeVolumeScatter'); v.inputs[0].default_value=(*col,1); v.inputs[1].default_value=d; v.inputs[2].default_value=.5; m.node_tree.links.new(v.outputs[0],o.inputs[1]); return box(c,box_,m)
def camera(loc,target,lens=50,focus=None,f=2.8):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=_link(bpy.data.objects.new('c',c)); o.location=loc; o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if focus is not None: c.dof.use_dof=True; c.dof.focus_distance=(V(focus)-V(loc)).length; c.dof.aperture_fstop=f
    return o
def render(path,w=1920,h=1080,samples=160,bg=(.004,.003,.003),exposure=0,look='AgX - Medium High Contrast'):
    s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=d.type=='OPTIX'
    s.cycles.device='GPU'; s.cycles.samples=samples; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02; s.cycles.use_denoising=True; s.cycles.denoiser='OPTIX'; s.cycles.max_bounces=8; s.cycles.transparent_max_bounces=16; s.cycles.sample_clamp_indirect=6
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(*bg,1)
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as x: print(x)
    s.view_settings.exposure=exposure; s.render.resolution_x=w; s.render.resolution_y=h; s.render.filepath=path; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
