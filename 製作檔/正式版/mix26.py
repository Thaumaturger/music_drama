import sys,json,subprocess,re,numpy as np; sys.path.insert(0,'sfx'); from make import lu,soft; SR=48000
T=json.load(open('cut/tl26.json',encoding='utf-8')); N=int(T['total']*SR)+SR
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def pad(x): y=np.zeros((N,2)); y[:min(N,len(x))]=x[:N]; return y
vo=pad(rd('cut/vo26.wav'))*1.46; film=pad(rd('cut/film26.wav')); X=np.zeros((N,2)); V=T['VI']; duckdb=np.full(N,-10.)
for i,(t,d,v,n) in enumerate(V):
    if v[0] not in('anim','river'): continue
    x=rd(f'sfx/w26/cut{i:03d}.wav')[round((v[2] if v[0]=='anim' else 0)*SR):]; clip=i+1<len(V) and V[i+1][2][0]=='clip'; L=round((d+(0 if clip else .5))*SR) if v[0]=='anim' else len(x); x=x[:L].copy(); k=min(len(x),round(.45*SR)); x[-k:]*=np.linspace(1,0,k)[:,None]**1.3; k=2400; x[:k]*=np.linspace(0,1,k)[:,None]
    a=round(t*SR); q=x[:N-a]; X[a:a+len(q)]+=q
    if v[0]=='anim' and '音樂一停' in v[1]: duckdb[a:a+round(d*SR)]=-5
tr=rd('sfx/wav/trans.wav')
for t in T['TR']: a=round((t-1.45)*SR); X[a:a+len(tr)]+=tr
sp=sorted((a[2],a[2]+a[4]) for a in T['AU'] if a[0]=='vo'); M=[]
for a,b in sp:
    if M and a-M[-1][1]<.9: M[-1][1]=b
    else: M.append([a,b])
g=np.zeros(N)
for a,b in M:
    i,j=round((a-.12)*SR),round((b+.10)*SR); u,w=round(.2*SR),round(.5*SR); g[i:j]=1; g[i-u:i]=np.maximum(g[i-u:i],np.linspace(0,1,u)); g[j:j+w]=np.maximum(g[j:j+w],np.linspace(1,0,w))
D=X*10**(duckdb*g/20)[:,None]
def wr(b,p): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-t',f"{T['total']:.3f}",'-c:a','pcm_s16le',p],input=b.astype(np.float32).tobytes(),check=True)
wr(X,'sfx/stem26.wav'); wr(film+D,'sfx/clean26.wav'); wr(film+vo+D,'sfx/guide26.wav')
r=lambda x:20*np.log10(np.sqrt((x*x).mean())+1e-9); s=g>.99
print('speech blocks',len(M),'| while talking: voice %.1f dB, effects %.1f dB'%(r(vo[s]),r(D[s])))
W=[]
for a,b in sp: i,j=round(a*SR),round(b*SR); W.append((r(vo[i:j])-r(D[i:j]),a))
W.sort(); print('closest voice/effects margins',[('%.1f dB @%d:%02d'%(m,a//60,a%60)) for m,a in W[:5]]); print('peaks clean %.2f guide %.2f'%(np.abs(film+D).max(),np.abs(film+vo+D).max()),'| film overlap during clips %.4f'%max(np.abs(D[round(t*SR)+SR//2:round((t+d)*SR)-2*SR]).max() for t,d,v,n in V if v[0]=='clip'))
