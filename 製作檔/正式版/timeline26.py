import os; os.makedirs('cut/vo26',exist_ok=True)
import sys,json,subprocess,wave,os,re,array,math; sys.path.insert(0,'cut'); from plan26 import *
sys.stdout.reconfigure(encoding='utf-8'); HERE=os.path.abspath('cut')
if '--tts' in sys.argv:
    with open('cut/vo26.tsv','w',encoding='utf-8') as f:
        for n,_,_,bl in SC:
            k=0
            for ss,_,_ in bl:
                for s in ss: f.write(f'{n:02d}_{k:02d}\t'+re.sub('〈|〉','',s).replace('《','').replace('》','')+'\n'); k+=1
    for x in os.listdir('cut/vo26'): os.remove('cut/vo26/'+x)
    print(subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File','cut/tts.ps1','-list',HERE+'\\vo26.tsv','-out',HERE+'\\vo26'],capture_output=True,text=True).stdout)
def vlen(p):
    w=wave.open(p); a=array.array('h',w.readframes(w.getnframes())); r=w.getframerate(); T=250
    i=next(i for i,x in enumerate(a) if abs(x)>T); j=next(j for j in range(len(a)-1,0,-1) if abs(a[j])>T); return max(0,i/r-.04),min(len(a)/r,j/r+.10)
dc={'第四批/01_颱風片場':10.5,'第四批/02_空心人':10.5,'第四批/03_大使館屋頂':11.5}
def alen(f):
    if f not in dc: dc[f]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A+f+'.mp4'],capture_output=True,text=True).stdout)
    return dc[f]
R=lambda t:round(t*30)/30
GAP=.36; t=0; VI=[];AU=[];SUB=[];SCN=[];TR=[]
for idx,(n,sec,title,bl) in enumerate(SC):
    nxt=SC[idx+1][1] if idx+1<len(SC) else 0; t0=t; k=0
    if sec: TR.append(t)
    for bi,(ss,vs,mn) in enumerate(bl):
        b0=t; p=b0+((1.7 if sec else .7) if bi==0 else .25); st=p
        for s in ss:
            f=f'cut/vo26/{n:02d}_{k:02d}.wav'; a,b=vlen(f); AU.append(('vo',f,p,a,b-a)); SUB.append((p,p+b-a+.15,s)); p+=b-a+GAP; k+=1
        narr=(p-b0+((1.6 if nxt else .6) if bi==len(bl)-1 else 0)) if ss else 0
        fix=0
        for v in vs:
            if v[0]=='clip': fix+=v[2]
            if v[0]=='anim': fix+=(v[3] or alen(v[1]))-v[2]
            if v[0]=='river': fix=5.5 if v[1]<4 else 4
        if len(bl)==1 and vs[0][0]=='slide': mn=max(mn,7)
        if vs[0][0]=='warn': pass
        d=R(max(narr,fix,mn)) if not(vs[0][0]=='clip') else R(fix)
        VI.append((t,d,vs[0],n))
        if vs[0][0]=='clip': AU.append(('clip',vs[0][1],t,0,d))
        t=R(t+d)
    SCN.append((n,title,t0,t))
D=1560-t; print('left over before the last page was stretched: %.2f'%D)   # land exactly on 26:00
i=len(VI)-2; assert VI[i][2][0]=='slide' and VI[i][3]==44 and VI[i][1]+D>=7,(D,VI[i]); VI[i]=(VI[i][0],R(VI[i][1]+D),*VI[i][2:]); VI[i+1]=(R(VI[i+1][0]+D),*VI[i+1][1:]); SCN[-1]=(*SCN[-1][:3],1560.0); t=1560.0
json.dump({n:f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for n,_,a,b in SCN},open('cut/times26.json','w',encoding='utf-8'),ensure_ascii=False)
json.dump(dict(total=t,VI=VI,AU=AU,SUB=SUB,SCN=SCN,TR=TR),open('cut/tl26.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
m=lambda x:f'{int(x//60)}:{x%60:04.1f}'
print('total',m(t),'narration',m(sum(a[4] for a in AU if a[0]=='vo')),'clips',m(sum(a[4] for a in AU if a[0]=='clip')),'chars',sum(len(s) for *_,s in SUB))
for n,ti,a,b in SCN: print(n,ti,m(a),f'{b-a:.1f}s')
