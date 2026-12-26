import sys,os,subprocess,re,concurrent.futures as cf; sys.path.insert(0,'sfx'); from shots import *; import json
def wr(b,p): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',p],input=b.astype(np.float32).tobytes(),check=True)
def lu(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,errors='replace').stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
def soft(b,c=.6): a=np.abs(b); return np.where(a<c,b,np.sign(b)*(c+(.84-c)*np.tanh((a-c)/(.84-c))))
def one(k,D,fn,tgt,p):
    seed(k); T=Track(D); fn(T); b=T.b; wr(b,p); I,_=lu(p); b=soft(b*10**((tgt-I)/20)); b[-N(.15):]*=np.linspace(1,0,N(.15))[:,None]; wr(b,p); I,P=lu(p); return f'{k:12s} {D:6.2f}s {I:6.1f} LUFS peak {P:5.1f}'
if __name__=='__main__':
    J=[(k,d,f,g,f'sfx/wav/{k}.wav') for k,(f,_,d,g) in SH.items() if k in('storm','evac','hollow')]
    TL=json.load(open('cut/tl26.json',encoding='utf-8')); nm={v[1]:k for k,v in SH.items()}; TAIL=.5   # versions cut to the rough cut's own lengths
    for i,(t,d,v,n) in enumerate(TL['VI']):
        if v[0]=='anim': k=nm[v[1]]; f,_,L,g=SH[k]; J.append((f'cut{i:03d}_{k}',d+v[2]+TAIL,f,g,f'sfx/w26/cut{i:03d}.wav'))
        if v[0]=='river': s=v[1]; J.append((f'cut{i:03d}_river{s}',d+.6,(lambda T,s=s:river1(T,s,s==4)),-24,f'sfx/w26/cut{i:03d}.wav'))
    n=int(sys.argv[1]); m=int(sys.argv[2]); [print(one(*j),flush=True) for j in J[n::m]]
