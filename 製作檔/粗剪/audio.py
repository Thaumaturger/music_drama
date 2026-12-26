import json,subprocess,re,sys; import numpy as np; sys.stdout.reconfigure(encoding='utf-8')
T=json.load(open('cut/tl.json',encoding='utf-8')); SR=48000; N=int(T['total']*SR)+SR; film=np.zeros((N,2),np.float32); vo=np.zeros((N,2),np.float32)
def load(p,ss,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*(['-ss',f'{ss:.3f}'] if ss else []),'-t',f'{d:.3f}','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def loud(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,errors='replace').stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
for k,p,t,ss,d in T['AU']:
    f=p if k=='vo' else f'cut/clip/src{p:02d}.mkv'; x=load(f,ss,d); 
    if k=='vo': g=10**((-19-VL)/20) if 'VL' in globals() else 1
    if k=='clip': I,P=loud(f); g=10**(min(-19.5-I,-1.5-P)/20); n=int(.25*SR); x[:n]*=np.linspace(0,1,n)[:,None]; n=int(.5*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
    i=round(t*SR); b=vo if k=='vo' else film; x=x[:N-i]; b[i:i+len(x)]+=x*g
def save(a,p): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-t',f"{T['total']:.3f}",'-c:a','pcm_s16le',p],input=a.tobytes())
save(vo,'cut/vo_raw.wav'); I,P=loud('cut/vo_raw.wav'); g=10**(min(-19-I,-1.5-P)/20); save(film,'cut/film.wav'); save(film+vo*g,'cut/guide.wav')
print('vo',I,P,'gain %.2f'%g,'| film',loud('cut/film.wav'),'| guide',loud('cut/guide.wav'),'overlap',float(np.max(np.minimum(np.abs(film).max(1),np.abs(vo).max(1)))))
