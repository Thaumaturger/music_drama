import sys,json,subprocess,os,math,concurrent.futures as cf; sys.path.insert(0,'cut'); sys.stdout.reconfigure(encoding='utf-8'); from plan26 import A
from PIL import Image,ImageDraw,ImageFont
T=json.load(open('cut/tl26.json',encoding='utf-8')); os.makedirs('cut/seg26',exist_ok=True)
im=Image.new('RGB',(1920,1080),(12,10,9)); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype('C:/Windows/Fonts/msjhbd.ttc',s); d.text((960,490),'以下片段含槍擊與傷者畫面',font=F(76),fill=(240,215,180),anchor='mm'); d.text((960,600),'《現代啟示錄》（1979）',font=F(38),fill=(225,110,40),anchor='mm'); im.save('cut/warn.png')
ENC=['-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-video_track_timescale','15360','-an','-threads','4']
CL='crop=708:480:8:0,scale=1416:1080:flags=lanczos,setsar=1'
def sl(n,k): p=f'build/ppt/png26/s{n:02d}_{k}.png'; return p if os.path.exists(p) else f'build/ppt/png26/s{n:02d}_9.png'
sys.path.insert(0,'sfx'); import re
DIR={f:k for k,f in re.findall(r"(\w+)=\(\w+,'([^']+)',[\d.]+,-\d+\)",open('sfx/shots.py',encoding='utf-8').read())}
def pose_list(v,du,o):
    d='zhizha/c/'+DIR[v[1]]; N=len([x for x in os.listdir(d) if re.fullmatch(r'\d{4}\.png',x)]); s0=round(v[2]*10); L=list(range(s0,N)); x=N-1; dr=-1
    while len(L)<math.ceil(du*10)+1:
        x+=dr
        if x<=N-7 or x>=N-1: dr*=-1
        L.append(x)
    p=o[:-4]+'.txt'; open(p,'w').write(''.join(f"file '../../{d}/{q:04d}.png'\nduration 0.1\n" for q in L)); return ['-f','concat','-safe','0','-i',p]
def go(i):
    t,du,v,n=T['VI'][i]; o=f'cut/seg26/{i:03d}.mp4'; nf=round((t+du)*30)-round(t*30); k=v[0]; full='scale=1920:1080,setsar=1'
    if k=='slide': a=['-loop','1','-framerate','30','-i',sl(n,v[1])]; f=full
    elif k=='warn': a=['-loop','1','-framerate','30','-i','cut/warn.png']; f=full
    elif k=='still': a=['-ss',str(v[2]),'-i',f'cut/clip/src{v[1]:02d}.mkv']; f=CL+',pad=1920:1080:252:0,trim=end_frame=1,tpad=stop_mode=clone:stop=-1,fps=30'
    elif k=='freeze': a=['-ss','2.75','-i','cut/clip/src02.mkv']; f=CL+',crop=768:432:390:0,scale=1920:1080:flags=lanczos,eq=brightness=0.05:contrast=1.15,trim=end_frame=1,tpad=stop_mode=clone:stop=-1,fps=30'
    elif k=='clip': a=['-i',f'cut/clip/src{v[1]:02d}.mkv']; f=("select='not(between(t,19.24,19.71))'," if v[1]==10 else '')+CL+f',pad=1920:1080:252:0,fps=30:start_time=0,fade=t=in:d=0.3,fade=t=out:st={du-.4:.3f}:d=0.4,tpad=stop_mode=clone:stop=-1'
    elif k=='anim': a=pose_list(v,du,o); f=full+',fps=30,tpad=stop_mode=clone:stop=-1'
    elif k=='river':
        s=v[1]; b=55*s; need=math.ceil(du*10)+1; tail=list(range(b+30,b+55)) if s<4 else []; seq=list(range(b,b+30)); x=29; dr=-1
        while len(seq)+len(tail)<need:
            x+=dr
            if x<=12 or x>=29: dr*=-1
            seq.append(b+x)
        L=(seq+tail)[-need:] if len(seq+tail)>need and s==0 else (seq+tail)[:need]
        p=f'cut/seg26/r{s}.txt'; open(p,'w').write(''.join(f"file '../../zhizha/c/river/{q:04d}.png'\nduration 0.1\n" for q in L)); a=['-f','concat','-safe','0','-i',p]; f=full+',fps=30,tpad=stop_mode=clone:stop=-1'
    r=subprocess.run(['ffmpeg','-v','error','-y',*a,'-vf',f,'-frames:v',str(nf),*ENC,o],capture_output=True,text=True,encoding='utf-8',errors='replace')
    g=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',o],capture_output=True,text=True).stdout or 0)
    return i,k,nf,g,r.stderr[-200:]
with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(go,[i for i,x in enumerate(T['VI']) if '--all' in sys.argv or ('--slides' in sys.argv and x[2][0]=='slide') or ('--new' in sys.argv and x[2][0]=='anim' and x[2][1].startswith('第四批')) or len(sys.argv)==1 and not (x[2][0]=='anim' and x[2][1].startswith('第四批'))]))
open('cut/seg26/list.txt','w').write(''.join(f"file '{i:03d}.mp4'\n" for i in range(len(T['VI']))))
bad=[r for r in R if r[2]!=r[3] or r[4]]; print(len(R),'segments; problems:',bad)
