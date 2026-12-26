# One function per animation; times in seconds, read off the pose functions (frame/10). D may be longer than the picture.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kit import *
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def bed(T,fn,g=1,t0=0,t1=None,fi=.4,fo=.6): L=(T.d if t1 is None else min(t1,T.d))-t0; return T.wide(lambda:fn(L),t0,g,fi,fo) if L>.05 else T
def steps(T,ts,g=.8,p0=0,p1=0):
    for i,t in enumerate(ts): T.add(step(),t,g*(1 if i%2 else .82),p0+(p1-p0)*i/max(1,len(ts)-1))
def flyby(T,t0,t1,p0,p1,g=1,near=.8): L=min(t1,T.d)-t0; x=np.linspace(0,1,N(L)); T.add(heli(L,near*np.sin(PI*x)**.8+.05,R_.g.uniform(10.2,11.4)),t0,g,p0+(p1-p0)*x,.5,.5)
def open_(T):
    for j in range(7): T.add(slide(1.0,.7+.07*j),.2+.4*j,.55,(-.8 if j%2 else .8)); T.add(thud(75+6*j,.05,.4),.9+.4*j,.28,(-.3 if j%2 else .3))
    bed(T,wind,.7); bed(T,crickets,.7,2.6,None,1.5); T.add(slide(.8),3.0,.35); T.add(slide(.8),3.4,.35); T.add(thud(110,.04),4.6,.35); bed(T,lambda L:water(L,.3),.7,3.8); T.add(engine(T.d-4.2),4.2,.45,.05,1,.8)
    for i in range(3): flyby(T,4.6+.3*i,10.6+.3*i,.9,-.7,.55)
    T.add(slide(.9),8.7,.6); T.add(thud(62,.13,.5),9.55,.9)
def river1(T,i,last):
    D=T.d-.6; w=lambda L:water(L,.45); bed(T,w,.8); m=0 if last else D-2.5   # 0.6 s overlap into the next station
    T.add(engine(D+.6),0,.28,0,.4,.6)
    if not last: L=D-m; T.add(engine(L+.5,14),m,.65,0,.4,.8); T.add(splash(1.5),m+.1,.10,.1,.4,.8); T.add(slide(.8),m+.1,.4)
    if i==0: T.add(slide(.9),.45,.5); T.add(thud(95,.05),1.15,.4)
    if not last: T.add(slide(.8),D-.8,.45)
    if i==0: E=min(D,m+1.4); T.add(heli(E,np.linspace(.7,.45,N(E))),0,.6,np.linspace(.4,-.6,N(E)),.3,.8); bed(T,fire,.45,0,E); T.add(boom(2.2),2.1,.25,.4)
    if i==1: E=m+1.2; bed(T,claps,.9,0,E); bed(T,crowd,1.0,0,E)
    if i==2: bed(T,birds,.5,0,m+1); T.add(creak(.9,120),.9,.5,.3); T.add(creak(.7,150),2.2,.4,.3); 
    if i==3: bed(T,lambda L:fire(L,22),.8,0,m+1.2); [T.add(boom(2.4),t,g,p) for t,g,p in((.5,.35,-.7),(2.4,.5,.6),(4.4,.32,-.4),(6.2,.4,.7)) if t<D-1]
    if i==4: bed(T,crickets,.8); bed(T,fire,.4); [T.add(drum(),.3+.9*k,.55 if k%2==0 else .35) for k in range(int(D/.9))]
def river(T): 
    t=0
    for i in range(5): d=5.5 if i<4 else T.d-22; S=Track(d+.6); river1(S,i,i==4); a=N(t); q=S.b[:len(T.b)-a]; T.b[a:a+len(q)]+=q; t+=5.5
def heli_(T): 
    D=T.d; bed(T,wind,.5)
    for i,(a,b,g) in enumerate(((-.6,5.2,.9),(.2,6.6,.8),(1.0,7.8,.9),(1.8,9.0,.75),(2.8,D,.7))): flyby(T,max(0,a),b,.8,-.8,g*.7,.9)
    bed(T,lambda L:heli(L,np.full(N(L),.45)),.35)
def village(T):
    bed(T,wind,.45); bed(T,birds,.8,0,5.2,.3,1.2); T.add(bell(740,2.2),.5,.22,.35); T.add(bell(740,2.6),1.35,.22,.35); steps(T,[.3+.29*i for i in range(15)],.28,-.3,.1)
    L=T.d-4.0; e=np.interp(tt(L),[0,1.5,4.6,L],[.02,.18,.95,.35 if L>6 else .9]); T.wide(lambda:heli(L,e,R_.g.uniform(10.3,11.2)),4.0,.95,1.2,1.2)
def end(T):
    D=T.d; e=env(D,((0,0),(1.2,.05),(3,.35),(6,.9),(9,1),(10.8,.35),(12.2,.05),(D,0))); bed(T,lambda L:water(L,.3),.55,0,None,.5,1.5); T.add(engine(D)*env(D,((0,1),(6,.5),(11,.25),(D,.0))),0,.30,.1)
    T.wide(lambda:fire(D,26)*e,0,1.5); T.wide(lambda:band(nz(D),40,260)*.12*e**2,0,.8); T.add(crickets(D)*env(D,((0,1),(4,.6),(6,0),(D,0))),0,.7,-.4); [T.add(rip(.35),t,.12,p) for t,p in((3.2,-.4),(4.6,.5),(5.9,-.6),(7.3,.7),(8.6,-.2))]
def fan(T):
    D=T.d; n=N(D); t=tt(D); r=np.interp(t,[0,1.4,3,4.6,5.9,D],[.9,.95,2.4,5.6,10.6,10.9]); ph=2*PI*np.cumsum(r)/SR; T.wide(lambda:band(nz(D),110,900)*(.5+.5*np.cos(ph))**4*.55*env(D,((0,.75),(4,1),(5.9,.45),(7,0),(D,0))),0,1)
    T.add(tick(300,2500,.003)*0,0); [T.add(tick(500,2600,.005),x,.10) for x in(.55,1.6,2.55)]; T.add(slide(1.3),3.6,.6,-.6); T.add(slide(1.3),3.6,.6,.6); T.add(slide(.9),4.1,.45); T.add(thud(80,.08),5.2,.3)
    p=np.interp(t,[0,6.8,9.6,D],[.05,.05,-.95,-.95]); T.add(heli(D,env(D,((0,.0001),(4.2,.0001),(5.9,.85),(7,.95),(9.4,.35),(D,.12))),r),0,1.0,p)
def book(T):
    D=T.d; bed(T,wind,.25); T.add(creak(1.0,95),.9,.35,-.2); T.add(slide(2.0,.7),.9,.7,-.2); T.add(thud(70,.09,.7),2.85,.65,-.4); [T.add(slide(.35,1.3),x,.25,-.2) for x in(3.1,3.45)]
    bed(T,lambda L:water(L,.6),1,3.2,None,1.4); L=D-3.2; k=band(nz(.22),200,2400)*dec(.22,.06); T.add(rm(cv(imp(L,3.6,.02),k),.07),3.2,.7,0,1.4,.8); k=band(nz(.3),90,1500)*np.minimum(1,tt(.3)/.03)*dec(.3,.08); T.add(rm(cv(imp(L,1.8,.02),k),.07),3.2,.8,-.1,1.4,.8); T.add(slide(.6),6.95,.7,.4); T.add(slide(.6),7.5,.7,.4); T.add(thud(100,.04),7.95,.3,.4); T.add(whistle(1.3),8.7,.32,-.1); T.add(whistle(.5),10.2,.26,-.1)
def ski(T):
    D=T.d; e=env(D,((0,1),(8,1),(9.6,.32),(D,.22))); T.wide(lambda:water(D,1)*e,0,1); T.add(engine(D,15)*env(D,((0,1),(8,1),(10,.18),(D,.05))),0,.9,-.4); T.wide(lambda:rm(band(nz(D),700,5200)*slow(D,3,.4,1),.035)*env(D,((0,1),(8,1),(9,0),(D,0))),0,.9); [T.add(splash(.9),x,.28,.45) for x in(1.1,2.9,4.0,6.6,7.7)]; T.add(splash(1.6),5.05,1.0,-.05); T.add(thud(70,.1,.3),5.1,.5); T.add(creak(.9,130),5.4,.6); T.add(creak(.7,150),6.3,.4); bed(T,birds,.35,8.6,None,1.5) if D>11 else None
def napalm(T):
    D=T.d; bed(T,wind,.35,0,3); bed(T,birds,.5,0,1.2,.1,.5); [T.add(jet(3.4),.0+.2*i,.65,np.linspace(.9,-.9,N(3.4))) for i in range(3)]
    for i in range(6): T.add(boom(3,1.2),2.0+.42*i,.55+.05*(i%2),.8-.3*i)
    T.wide(lambda:fire(D,28)*env(D,((0,0),(2,.0),(3,.9),(6,1),(D,.6))),0,1.5); T.wide(lambda:rm(band(nz(D),35,200),.10)*env(D,((0,0),(2,0),(3.2,1),(7,.6),(D,.35))),0,.7)
def puppet(T):
    D=T.d; bed(T,wind,.15); T.add(slide(1.1),.2,.5,-.5); T.add(creak(.9,140),.4,.7,-.5); T.add(slide(1.1),.8,.5,.5); T.add(creak(.9,155),1.0,.7,.5)
    for x,p in((1.35,-.5),(1.5,-.5),(1.9,.5),(2.05,.5)): T.add(tick(500,2600,.010),x,.55,p)
    T.add(slide(.7),2.4,.35,-.5); T.add(bell(1480,1.4,.3),3.05,.55,-.5); [T.add(creak(.5,120+20*i),x,.35,p) for i,(x,p) in enumerate(((3.7,-.5),(4.2,.5),(5.8,-.5)))]; T.add(slide(.6),4.5,.4,.5); T.add(thud(80,.09,.9),5.2,.95,.5)
    T.add(snap(),6.6,1.0,.5); [T.add(tick(350,2200,.014),7.2+x,g,.5) for x,g in((0,1.1),(.09,.9),(.21,.7),(.30,.5),(.47,.35))]; T.add(thud(75,.12,.6),7.25,.95,.5); T.add(slide(1.0),7.2,.35,.5)
def rise(T):
    D=T.d; bed(T,lambda L:water(L,.25),1); bed(T,crickets,.9); bed(T,lambda L:drone(L,48),.9,.5,None,2.5,1.5); bed(T,fire,.22); L=3.0; T.add(rm(band(nz(L),90,620)*slow(L,9,.1,1),.09)*np.sin(PI*tt(L)/L),1.1,.9); T.add(splash(1.2),2.3,.16); [T.add(tick(900,2600,.006),x,.25,p) for x,p in((3.9,.1),(4.9,-.1),(5.4,.15),(7.9,.0))]; T.add(drum(),4.4,.9); T.add(drum(),5.6,.5); T.add(splash(1.4),6.4,.22); T.add(rm(band(nz(2.2),90,620)*slow(2.2,9,.1,1),.09)*np.sin(PI*tt(2.2)/2.2),6.2,.7)
def kneel(T):
    D=T.d; bed(T,fire,.55); bed(T,crickets,.5); [T.add(drum(),x,.8 if i%2==0 else .5) for i,x in enumerate(np.arange(.2,6.4,.62))]
    w=np.linspace(0,1,2001); st=[.8+5.2*w[np.argmax(sm(w)>=k/13)] for k in range(1,14)]; steps(T,st,.8); [T.add(slide(.45,.8),3.4+.17*i,.22,(-1)**i*(.3+.04*i)) for i in range(14)]; [T.add(thud(90,.04,.3),3.6+.17*i,.16,(-1)**i*(.3+.04*i)) for i in range(14)]
    T.add(slide(.3),6.6,.3,.1); T.add(clang(),7.15,.75,.1); T.add(clang(.6),7.38,.25,.1); steps(T,[7.0+.3*i for i in range(4)],.5,.8,.4); steps(T,[8.3+.34*i for i in range(int((min(D,11.6)-8.3)/.34))],.75,0,-.2)
def apoc(T):
    D=T.d; bed(T,birds,.6,0,3.4,.2,1); bed(T,lambda L:water(L,.3),.6,0,4.6,.2,.8); T.add(rip(.45),2.2,.65); T.add(rip(.5),3.0,.8); T.add(rip(.6),3.7,.95); T.add(rip(1.1),4.45,1.1); T.add(slide(1.4),4.5,.8,-.6); T.add(slide(1.4),4.5,.8,.6); T.wide(lambda:fire(D,24)*env(D,((0,.0),(2,.04),(4.4,.3),(5.6,1),(D,.9))),0,1.4); T.add(boom(2.6),5.1,.35)
def record(T):
    D=T.d; bed(T,vinyl,1.2,.9,None,.05); T.add(creak(.4,90),.3,.25,.2); T.add(thud(140,.03,.8),.95,.55,.1); T.add(rip(.12),.98,.12,.1)
    for i in range(4):
        a=3.2*i; T.add(slide(.7),a+.1,.55,.7); T.add(thud(100,.04),a+.62,.3,.5)
        if i<3: T.add(slide(.6),a+2.7,.45,.8)
        L=2.9 if i<3 else D-a-.4; t0=a+.35
        if i==0: T.add(heli(L,np.full(N(L),.7)),t0,.6,.3,.4,.5)
        if i==1: T.add(water(L,.9),t0,1.3,.3,.4,.5); T.add(engine(L),t0,.5,.3,.4,.5)
        if i==2: T.add(claps(L),t0,1.1,.4,.4,.5); T.add(crowd(L),t0,1.2,.2,.4,.5)
        if i==3: T.add(fire(L,22),t0,1.2,.3,.4,.8)
def tape_(T):
    D=T.d; s=5.8; T.wide(lambda:tape(s),0,1.6,.05,.02); T.wide(lambda:heli(s,np.full(N(s),.8)),0,.8,.2,.03); T.add(rm(band(nz(s),350,2600)*slow(s,6,.2,1),.05),0,.5,.45,.1,.02); T.add(thud(170,.025,1.),s,.9,-.5); T.add(tick(900,5000,.006),s+.09,.8,-.5); L=D-s; T.wide(lambda:wind(L),s,.16,.8,.6); T.add(slide(.5,1.4),6.6,.08,.7); T.add(slide(.5,1.4),7.6,.08,.4); T.add(slide(.4,1.4),8.6,.07,.1)
def cinema(T):
    D=T.d; bed(T,proj,1.5); T.wide(lambda:heli(D,env(D,((0,.35),(3,.75),(6,.6),(8.5,.2),(D,.1)))),0,.55,.3,.8); T.wide(lambda:(claps(D,150)+crowd(D))*env(D,((0,0),(2.7,0),(4,1),(6.8,1),(8.4,.0),(D,0))),0,1.2); T.add(boom(3),5.0,.7); T.wide(lambda:fire(D,20)*env(D,((0,0),(5,0),(5.7,1),(8.5,.4),(D,.25))),0,.9); steps(T,[7.85+.42*i for i in range(7)],1.1,.1,.9)
def voice(T):
    D=T.d; bed(T,wind,1.0); bed(T,birds,.45); bed(T,lambda L:rm(band(nz(L),1500,7000)*slow(L,1.4,.02,1)**2,.018),1); steps(T,[2.8+.24*i for i in range(10)],.8,-.3,-.9); steps(T,[2.9+.24*i for i in range(10)],.8,.3,.9); steps(T,[5.5+.4*i for i in range(7)],.45); T.wide(lambda:birds(D-5,1.4),5.0,.5,1)
def dream(T):
    D=T.d; bed(T,groove,1.2); bed(T,neon,1.1); [T.add(tick(1800,6000,.002),.3*i,.10,-.4) for i in range(int(D/.3))]; bed(T,crowd,.35); T.add(heli(D,env(D,((0,.12),(1,.2),(3.2,.7),(4,.7),(9.6,.10),(D,.05)))),0,.75,np.interp(tt(D),[0,3.5,9.6,D],[.2,.2,.95,.95])); [T.add(slide(.35,1.5),4.4+.46*i,.32*(1-.07*i),min(.95,-.4+.13*i)) for i in range(11)]
def lie(T):
    D=T.d; L=3.2; T.add(jet(L,.3),0,.7,np.linspace(-.1,-.95,N(L)))
    for i in range(3): T.add(fall(.9),.9+.4*i,.8,-.3-.15*i); T.add(boom(2.6),1.8+.4*i,.75,-.4-.12*i)
    T.add(fire(D-2,20)*env(D-2,((0,.2),(1.5,1),(D-2,.7))),2.0,.9,-.6,.3,.6); T.add(slide(.35),3.4,.3,-.5); T.add(thud(68,.11,1.),3.8,1.0,-.5); [T.add(slide(.18,1.5),4.35+.5*i+.16*k,.42,.35+.08*i) for i in range(4) for k in range(2)]; [T.add(tick(700,3000,.008),4.6+.5*i,.25,.4) for i in range(4)]; T.add(slide(.35),7.4,.35,.5); T.add(thud(60,.14,1.),7.8,1.25,.5)
def circle(T):
    D=12.0; X=Track(D+1); g=lambda c:np.maximum.reduce([np.exp(-((tt(D+1)-c-k*12)/.85)**2) for k in(-1,0,1)]); L=D+1; X.wide(lambda:wind(L),0,.4)
    X.wide(lambda:fire(L,22)*g(0),0,1.3); X.wide(lambda:band(nz(L),110,900)*(.5+.5*np.cos(2*PI*1.6*tt(L)))**4*.5*g(2),0,1); X.wide(lambda:heli(L,np.full(N(L),.8))*g(4),0,.8); X.wide(lambda:(water(L,.6)+.6*engine(L))*g(6),0,1.3); X.add(boom(2.4),7.6,.55,-.3); X.wide(lambda:fire(L,22)*g(8),0,.7); [X.add(drum(),9.2+.55*k,.8) for k in range(4)]; X.wide(lambda:crickets(L)*g(10),0,1); [X.add(creak(1.1,75),1+2*k,.22) for k in range(6)]
    b=X.b; k=N(1.); f=np.linspace(0,1,k)[:,None]; out=b[:N(D)].copy(); out[:k]=b[:k]*np.sqrt(f)+b[N(D):N(D)+k]*np.sqrt(1-f); m=min(len(out),len(T.b)); T.b[:m]+=out[:m]
def stars(T):
    bed(T,lambda L:water(L,.4),.55)
    for i,f in enumerate((523.3,587.3,659.3,784,880)): p=-.7+.35*i; T.add(slide(.4,1.2),.6+i,.25,p); T.add(thud(110,.035),1.0+i,.4,p); T.add(bell(f*1.0,1.6,.3),1.0+i,.55,p)
def thanks(T):
    D=T.d; bed(T,crickets,.6); bed(T,lambda L:water(L,.35),.8); bed(T,birds,.5); T.add(engine(D)*env(D,((0,1),(4,.55),(7,.15),(D,.05))),0,.6,np.interp(tt(D),[0,7,D],[0,.25,.25])); [T.add(slide(.10,.8),.2+.57*i,.13,-.3+.05*i) for i in range(12)]; T.add(slide(.9),5.75,.6); T.add(thud(62,.13,.5),6.55,.8)
def trans(T):
    for i in range(5): T.add(slide(.75,.7+.1*i),.05+.16*i,.6,-.8+.2*i); T.add(slide(.75,.7+.1*i),1.55+.14*i,.5,.2+.15*i)
    T.add(thud(70,.07,.4),1.05,.35)
def storm(T):
    D=T.d; e=env(D,((0,.12),(1.4,.25),(3.6,1),(8.6,1),(D,.8))); T.wide(lambda:band(nz(D),120,900)*slow(D,1.2,.45,1)*e*.55,0,1.2); T.wide(lambda:band(nz(D),1800,7000)*env(D,((0,0),(1.5,.0),(3.4,.8),(D,.8)))*.22,0,1); bed(T,birds,.5,0,1.6,.1,.8)
    [T.add(creak(.8,95+12*i),x,.6,p) for i,(x,p) in enumerate(((2.6,-.6),(3.7,.5),(4.9,-.2),(6.0,.6),(7.4,-.5)))]; [T.add(boom(3.0,1.0),x,g,p) for x,g,p in((4.4,.7,.4),(7.1,.8,-.3))]
    for x,p in((4.0,.1),(5.0,.5),(5.8,-.3)): T.add(rip(.5),x,.45,p); T.add(thud(90,.06,.9),x+.15,.5,p)
    T.add(creak(.7,130),6.5,.6,-.4); T.add(thud(65,.14,1.),7.35,1.1,-.3); [T.add(tick(400,2400,.012),7.4+x,.5,-.3) for x in(0,.11,.25,.36)]
def evac(T):
    D=T.d; T.wide(lambda:crowd(D)*env(D,((0,.5),(3.5,.7),(6,1),(8.4,.8),(D,.35))),0,1.1); T.add(heli(D,env(D,((0,.55),(3.6,.7),(5.4,1),(7.5,.6),(9.6,.18),(D,.05)))),0,1.0,np.interp(tt(D),[0,5.4,9.6,D],[-.1,0,.9,.9])); steps(T,[.8+.24*i for i in range(12)],.35,.4,.1); [T.add(creak(.6,170+15*i),x,.30,p) for i,(x,p) in enumerate(((1.6,-.6),(3.4,.4),(5.2,-.3),(7.0,.6),(8.8,-.1)))]
    bed(T,lambda L:fire(L,8),.45); [T.add(slide(.35,1.5),4.8+.45*i,.16,(-1)**i*.5) for i in range(9)]; T.wide(lambda:wind(D-8),8,.6,1.2,.6)
def hollow(T):
    D=T.d; bed(T,crickets,.6,0,3.4,.4,1.2); T.add(creak(1.2,80),1.8,.8); T.add(slide(1.3,.7),1.8,.6,-.3); T.add(slide(1.3,.7),1.8,.6,.3); T.add(thud(75,.1,.7),3.1,.6)
    e=env(D,((0,.1),(3,.25),(4.4,1),(6.8,.9),(D,.45))); T.wide(lambda:band(nz(D),160,1100)*slow(D,.9,.35,1)*e*.6,0,1.1); T.wide(lambda:rm(band(nz(D),2200,8000)*slow(D,7,.1,1),.02)*env(D,((0,0),(3,.1),(4,1),(6.6,.8),(7.8,.05),(D,0))),0,1.1); bed(T,lambda L:drone(L,55),.8,5.5,None,2,1); T.add(drum(),8.6,.6)
# shot: (function, animation file, seconds, loudness target LUFS)
SH=dict(storm=(storm,'第四批/01_颱風片場',10.5,-23),hollow=(hollow,'第四批/02_空心人',10.5,-26),evac=(evac,'第四批/03_大使館屋頂',11.5,-24),open=(open_,'1_開場片名',13,-24),river=(river,'2_沿河五站',26,-24),heli=(heli_,'3_直升機群',9.2,-22),village=(village,'4_安靜的村莊',9,-27),end=(end,'5_結尾燒毀',15,-23),fan=(fan,'備用/備用1_吊扇變旋翼',9,-24),book=(book,'備用/備用2_黑暗之心',12,-25),ski=(ski,'備用/備用3_滑水與小船',8.5,-24),napalm=(napalm,'備用/備用4_汽油彈',10,-21),puppet=(puppet,'備用/備用5_兩個木偶',11,-26),rise=(rise,'備用/備用6_水中升起',10,-27),kneel=(kneel,'備用/備用7_群眾跪下',11.5,-25),apoc=(apoc,'第三批/01_撕開明信片',9,-24),lie=(lie,'第三批/02_可以與不可以',11,-23),cinema=(cinema,'第三批/03_戲院',11.5,-24),voice=(voice,'第三批/04_誰的故事',11,-29),record=(record,'第三批/05_四首歌',13.8,-25),tape=(tape_,'第三批/06_音樂一停',10.5,-24),dream=(dream,'第三批/07_夢土',11,-25),circle=(circle,'第三批/08_繞了一圈_可循環',12,-25),stars=(stars,'第三批/09_五顆星',7.4,-25),thanks=(thanks,'第三批/10_謝謝觀看',11,-26),trans=(trans,'備用/素材3_紙張轉場_去背',3,-26))
