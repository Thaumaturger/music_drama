import sys,json,subprocess,wave,os,re,array,math; sys.path.insert(0,'cut'); from plan import *
sys.stdout.reconfigure(encoding='utf-8'); HERE=os.path.abspath('cut')
if '--tts' in sys.argv:
    with open('cut/vo.tsv','w',encoding='utf-8') as f:
        for n,_,_,bl in SC:
            k=0
            for ss,_,_ in bl:
                for s in ss: f.write(f'{n:02d}_{k:02d}\t'+re.sub('〈|〉','',s).replace('《','').replace('》','')+'\n'); k+=1
    for x in os.listdir('cut/vo'): os.remove('cut/vo/'+x)
    print(subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File','cut/tts.ps1','-list',HERE+'\\vo.tsv','-out',HERE+'\\vo'],capture_output=True,text=True).stdout)
def vlen(p):
    w=wave.open(p); a=array.array('h',w.readframes(w.getnframes())); r=w.getframerate(); T=250
    i=next(i for i,x in enumerate(a) if abs(x)>T); j=next(j for j in range(len(a)-1,0,-1) if abs(a[j])>T); return max(0,i/r-.04),min(len(a)/r,j/r+.10)
dc={}
def alen(f):
    if f not in dc: dc[f]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A+f+'.mp4'],capture_output=True,text=True).stdout)
    return dc[f]
R=lambda t:round(t*30)/30
t=0; VI=[];AU=[];SUB=[];SCN=[];TR=[]
for idx,(n,sec,title,bl) in enumerate(SC):
    nxt=SC[idx+1][1] if idx+1<len(SC) else 0; t0=t; k=0
    if sec: TR.append(t)
    for bi,(ss,vs,mn) in enumerate(bl):
        b0=t; p=b0+((1.7 if sec else .7) if bi==0 else .25); st=p
        for s in ss:
            f=f'cut/vo/{n:02d}_{k:02d}.wav'; a,b=vlen(f); AU.append(('vo',f,p,a,b-a)); SUB.append((p,p+b-a+.15,s)); p+=b-a+.42; k+=1
        narr=(p-b0+((1.6 if nxt else .6) if bi==len(bl)-1 else 0)) if ss else 0
        fix=0
        for v in vs:
            if v[0]=='clip': fix+=v[2]
            if v[0]=='anim': fix+=(v[3] or alen(v[1]))-v[2]
            if v[0]=='river': fix=5.5 if v[1]<4 else 4
        if len(bl)==1 and vs[0][0]=='slide' or (vs[-1][0]=='slide'): mn=max(mn,7)
        if vs[0][0]=='warn': pass
        d=R(max(narr,fix,mn)) if not(vs[0][0]=='clip') else R(fix)
        VI.append((t,d,vs[0],n))
        if vs[0][0]=='clip': AU.append(('clip',vs[0][1],t,0,d))
        t=R(t+d)
    if n in HOLD: SUB.append((t0+.5,t-.3,HOLD[n]))
    SCN.append((n,title,t0,t))
json.dump(dict(total=t,VI=VI,AU=AU,SUB=SUB,SCN=SCN,TR=TR),open('cut/tl.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
m=lambda x:f'{int(x//60)}:{x%60:04.1f}'
print('total',m(t),'narration',m(sum(a[4] for a in AU if a[0]=='vo')),'clips',m(sum(a[4] for a in AU if a[0]=='clip')),'chars',sum(len(s) for *_,s in SUB))
for n,ti,a,b in SCN: print(n,ti,m(a),f'{b-a:.1f}s')
