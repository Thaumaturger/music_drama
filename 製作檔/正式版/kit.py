# Synthesised sound kit (numpy only, no samples). Mono float arrays at 48 kHz; Track places them in stereo.
import numpy as np, zlib
SR=48000; PI=np.pi
class R_:                      # reproducible noise
    g=np.random.default_rng(1)
def seed(s): R_.g=np.random.default_rng(zlib.crc32(str(s).encode()))
N=lambda d:max(1,int(round(d*SR)))
tt=lambda d:np.arange(N(d))/SR
def nz(d): return R_.g.standard_normal(N(d))
def band(x,lo,hi,o=2):
    n=len(x); m=int(2**np.ceil(np.log2(n+4800))); X=np.fft.rfft(x,m); f=np.fft.rfftfreq(m,1/SR); f[0]=1e-3
    return np.fft.irfft(X/np.sqrt(1+(lo/f)**(2*o))/np.sqrt(1+(f/hi)**(2*o)),m)[:n]
def pk(x,a=1.): return x*a/(np.abs(x).max()+1e-9)
def rm(x,a=.1): return x*a/(np.sqrt((x*x).mean())+1e-9)
def cv(x,k):
    n=len(x); m=int(2**np.ceil(np.log2(n+len(k)))); return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(k,m),m)[:n]
def slow(d,hz=.6,lo=.4,hi=1.):  # slow random movement
    k=max(4,int(d*hz)+4); p=R_.g.uniform(0,1,k); x=np.linspace(0,k-1.001,N(d)); i=x.astype(int); f=x-i; f=f*f*(3-2*f); return lo+(hi-lo)*(p[i]*(1-f)+p[np.minimum(i+1,k-1)]*f)
def env(d,pts): x,y=zip(*pts); return np.interp(tt(d),x,y)
def dec(d,tau): return np.exp(-tt(d)/tau)
def imp(d,rate,jit=1.,amp=None):  # impulse train; rate number or array; jit 1 = Poisson
    n=N(d); x=np.zeros(n)
    if jit>=1: m=R_.g.random(n)<np.broadcast_to(rate,n)/SR; x[m]=(R_.g.pareto(2.2,m.sum())+.15).clip(0,2.4) if amp is None else amp
    else:
        ph=np.cumsum(np.broadcast_to(rate,n)/SR); i=np.flatnonzero(np.diff(np.floor(ph))>0); i=(i+R_.g.normal(0,jit*SR/np.mean(rate),len(i))).astype(int).clip(0,n-1); x[i]=1+R_.g.normal(0,.12,len(i))
    return x
def slide(d=.9,bright=1.): 
    t=tt(d)/d; e=np.sin(PI*t**.7)**1.6; return pk((band(nz(d),500*bright,5200*bright)*slow(d,28,.35,1)+.5*band(cv(imp(d,260),dec(.004,.0007)),900,8000))*e,.5)
def thud(f=85,tau=.07,n=.5): 
    d=tau*6; t=tt(d); return pk(np.sin(2*PI*(f*t+f*.5*.02*(1-np.exp(-t/.02))))*np.exp(-t/tau)+n*pk(band(nz(d),150,2600))*np.exp(-t/.012),.8)
def tick(lo=1500,hi=6000,tau=.004): return pk(band(nz(.04),lo,hi)*dec(.04,tau),.6)
def rip(d=.5):
    t=tt(d)/d; e=np.minimum(1,t*10)*(1-t)**.35; return pk((band(cv(imp(d,1500),dec(.004,.0009)),700,9000)*2+band(nz(d),900,7000)*.25)*slow(d,22,.3,1)*e,.9)
def fire(d,dens=16):
    c=band(cv(imp(d,dens)*np.sign(nz(d)),dec(.02,.0022)),900,9000)+.5*band(cv(imp(d,dens*3,amp=.3),dec(.02,.001)),2500,11000)
    return rm(band(nz(d),35,190)*slow(d,2.5,.35,1),.10)+rm(band(nz(d),300,1900)*slow(d,5,.2,1),.018)+pk(c,.75)
def water(d,force=.5):
    x=rm(band(nz(d),180,900+1800*force)*slow(d,1.3,.05,1)**2,.055); y=np.zeros(N(d))
    for _ in range(int(d*3)):
        i=R_.g.integers(0,max(1,N(d)-4000)); f=R_.g.uniform(380,900); t=np.arange(3800)/SR; y[i:i+3800][:]+= (np.sin(2*PI*(f*t+f*5*t*t))*np.exp(-t/.018)*R_.g.uniform(.03,.11))[:len(y[i:i+3800])]
    return x+y
def splash(d=1.1): t=tt(d); return pk(band(nz(d),350,5200)*(np.minimum(1,t/.02)*np.exp(-t/.22))*slow(d,30,.4,1),.8)+pk(water(d,1),.12)*np.exp(-t/.5)
def engine(d,rate=11):
    k=tt(.09); kr=(np.sin(2*PI*68*k)+.5*np.sin(2*PI*131*k))*np.exp(-k/.022); x=cv(imp(d,rate*slow(d,.4,.96,1.04),.03),kr); return rm(x,.08)+rm(band(nz(d),120,700),.012)
def heli(d,e=None,rate=10.8):  # e: 0 far .. 1 near
    e=np.ones(N(d))*.8 if e is None else e; r=rate*slow(d,.3,.985,1.015) if np.isscalar(rate) else rate; k=tt(.09); s=imp(d,r,.012)
    lo=cv(s,(np.sin(2*PI*(62*k-120*k*k)))*np.exp(-k/.024)); hi=cv(s,band(nz(.09),180,1500)*np.exp(-k/.013)); ph=np.cumsum(r)/SR*2*PI
    sw=band(nz(d),350,2600)*(.35+.65*(.5+.5*np.cos(ph))**3); wh=np.sin(2*PI*np.cumsum(1180+14*np.sin(2*PI*.7*tt(d)))/SR)
    return rm(lo,.12)*e**.8+rm(hi,.055)*e**1.5+rm(sw,.03)*e**1.7+.0035*wh*e**2
def wind(d): return rm(band(nz(d),110,620)*slow(d,.5,.2,1),.05)+rm(band(nz(d),900,3500)*slow(d,.8,.05,1)**2,.010)
def crickets(d,f=4350): t=tt(d); g=((t*1.55)%1<.42); return .05*np.sin(2*PI*f*t)*(np.maximum(0,np.sin(2*PI*31*t))**2)*band(g.astype(float),0.01,60)*slow(d,.4,.4,1)
def birds(d,rate=.9):
    y=np.zeros(N(d)); t0=R_.g.uniform(.1,.5)
    while t0<d-.5:
        f=R_.g.uniform(2300,3700); 
        for j in range(R_.g.integers(2,5)):
            L=R_.g.uniform(.05,.11); t=tt(L); i=N(t0+j*.13); c=np.sin(2*PI*(f*t+R_.g.uniform(-5000,6000)*t*t))*np.sin(PI*t/L)**2*.10; y[i:i+len(c)]+=c[:len(y[i:i+len(c)])]
        t0+=R_.g.exponential(1/rate)+.35
    return y
def jet(d=4,p=.45): t=tt(d)/d; a=np.exp(-((t-p)/.17)**2); m=1/(1+np.exp(-(t-p)*26)); return pk(band(nz(d),700,5200)*a*(1-m)+1.3*band(nz(d),90,1100)*np.maximum(a,np.exp(-(t-p).clip(0)/.28)*(t>p))*m+.6*band(nz(d),60,400)*a,.8)
def boom(d=2.8,big=1.): t=tt(d); return pk(band(nz(d),24,130*big)*np.exp(-t/.55)*(np.minimum(1,t/.008))*3+band(nz(d),150,1800)*np.exp(-t/.10)*.6+band(nz(d),60,420)*np.exp(-t/.9)*.45,.95)
def claps(d,dens=110): return rm(band(cv(imp(d,dens)*np.sign(nz(d)),nz(.03)*dec(.03,.006)),700,4200),.06)
def crowd(d): return rm(sum(band(nz(d),f*.8,f*1.25)*slow(d,5+i,.1,1)*g for i,(f,g) in enumerate(((420,1),(700,.8),(1150,.55),(2300,.2)))),.05)
def bell(f=620,d=2.5,a=.4): t=tt(d); return a*sum(g*np.sin(2*PI*f*r*t)*np.exp(-t*k/d) for r,g,k in((.5,.25,3),(1,1,4),(2.0,.55,6),(2.76,.35,9),(4.1,.18,14),(5.43,.10,20)))*np.minimum(1,t/.002)
def clang(d=1.2): t=tt(d); return pk(sum(np.sin(2*PI*f*t)*np.exp(-t/q) for f,q in((523,.30),(1187,.22),(1911,.15),(2874,.10),(4120,.06)))+band(nz(d),1500,7000)*np.exp(-t/.012),.7)
def drum(a=.8): return pk(thud(62,.20,.25),a)
def step(): d=.16; t=tt(d); return pk(thud(105,.022,.2)[:N(.1)],.35)[:N(.1)] if R_.g.random()<0 else pk(band(nz(d),90,1500)*np.exp(-t/.018)+.35*band(nz(d),1200,5000)*np.exp(-((t-.035)/.022)**2),.35)
def vinyl(d): return pk(band(cv(imp(d,9),dec(.004,.0005)),800,9000),.30)+rm(band(nz(d),300,7000),.0045)+.010*np.sin(2*PI*33*tt(d))
def tape(d): t=tt(d); return .020*np.sin(2*PI*100*t)+.012*np.sin(2*PI*200*t+1)+rm(band(nz(d),700,4200)*(.55+.45*np.sin(2*PI*7.5*t)),.016)+rm(band(nz(d),2500,9000),.006)
def neon(d): t=tt(d); return rm(band(np.sign(np.sin(2*PI*60*t))*.5+((t*120)%1-.5),100,2600)*slow(d,9,.6,1),.018)
def proj(d): return pk(cv(imp(d,18,.01),band(nz(.05),500,5200)*dec(.05,.006)),.16)+.012*np.sin(2*PI*95*tt(d))
def snap(): d=.5; t=tt(d); return pk(band(nz(d),1500,9000)*np.exp(-t/.004)+.6*np.sin(2*PI*(420*t-260*t*t))*np.exp(-t/.09),.8)
def creak(d=.8,f=170): t=tt(d); r=f*(1+.3*np.sin(PI*t/d))*slow(d,7,.85,1.15); return pk(band(cv(imp(d,r,.05),dec(.01,.0018)),350,3200)*np.sin(PI*t/d)**.7*slow(d,16,.3,1),.35)
def groove(d,bpm=112):         # muffled bar-room beat, original pattern
    y=np.zeros(N(d)); b=60/bpm; notes=[55,55,65.4,73.4,82.4,73.4,65.4,49]
    for i in range(int(d/b*2)):
        a=N(i*b/2); 
        if i%2==0: k=thud(58,.09,.1); y[a:a+len(k)]+=k[:len(y[a:a+len(k)])]
        t=tt(b*.45); q=np.sin(2*PI*notes[i%8]*2*t)*np.exp(-t/.16)*.55; y[a:a+len(q)]+=q[:len(y[a:a+len(q)])]
    return rm(band(y,40,360),.07)
def drone(d,f=52): t=tt(d); return .05*(np.sin(2*PI*f*t)+.6*np.sin(2*PI*f*1.498*t+.4*np.sin(.9*t))+.3*np.sin(2*PI*f*2.01*t))*slow(d,.5,.5,1)
def whistle(d=1.1): t=tt(d); e=np.minimum(1,t/.12)*np.minimum(1,(d-t)/.25); v=1+.006*np.sin(2*PI*6*t); p=np.cumsum(v)/SR*2*PI; return pk((np.sin(392*p)+.8*np.sin(494*p)+.6*np.sin(587*p)+1.2*pk(band(nz(d),400,2600),.5))*e,.45)
def fall(d=.9): t=tt(d); return .09*np.sin(2*PI*np.cumsum(1700-900*(t/d))/SR)*np.sin(PI*(t/d)**.6)
class Track:
    def __init__(s,d): s.d=d; s.b=np.zeros((N(d),2))
    def add(s,x,t=0,g=1.,pan=0.,fi=0.,fo=0.):
        i=N(t) if t>0 else 0; x=np.array(x,float)*g; n=min(len(x),len(s.b)-i)
        if n<=0: return s
        x=x[:n]; p=np.broadcast_to(pan,len(x) if np.ndim(pan)==0 else n)[:n] if np.ndim(pan)==0 else np.asarray(pan)[:n]
        k=min(N(fi) if fi else 48,n); x[:k]*=np.linspace(0,1,k); k=min(N(fo) if fo else 240,n); x[-k:]*=np.linspace(1,0,k)
        a=(p+1)*PI/4; s.b[i:i+n,0]+=x*np.cos(a)*1.414; s.b[i:i+n,1]+=x*np.sin(a)*1.414; return s
    def wide(s,fn,t=0,g=1.,fi=0.,fo=0.,e=None):  # two independent takes, left and right
        for p in(-.75,.75):
            x=fn()
            if e is not None: x=x*e[:len(x)]
            s.add(x,t,g*.72,p,fi,fo)
        return s
