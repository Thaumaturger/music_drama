import json,subprocess,re,sys,os; sys.stdout.reconfigure(encoding='utf-8')
T=json.load(open('cut/tl.json',encoding='utf-8')); O='cut/out3'; W=sys.argv[1]; os.makedirs(O,exist_ok=True)
def split(a,b,s,mx=24):
    if len(s)<=mx or s.startswith('【'): return [(a,b,s)]
    ps=re.findall(r'[^，、：；。？]+[，、：；。？」』]*',s); L=[''] 
    for p in ps:
        if L[-1] and len(L[-1]+p)>mx: L.append(p)
        else: L[-1]+=p
    n=sum(map(len,L)); r=[]; t=a
    for x in L: e=t+(b-a)*len(x)/n; r.append((t,e,x)); t=e
    return r
Q=[y for a,b,s in T['SUB'] for y in split(a,b,s)]; cl=lambda s:s if s.startswith('【') else re.sub('[，。；]$','',s)
def tc(t,sep): ms=round(t*1000); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}{sep}{ms%1000:03d}'
open(O+'/subs.srt','w',encoding='utf-8-sig').write('\n'.join(f'{i}\n{tc(a,",")} --> {tc(b,",")}\n{cl(s)}\n' for i,(a,b,s) in enumerate([q for q in Q if not q[2].startswith('【')],1)))
at=lambda t:f'{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}'
h='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: S,Microsoft JhengHei,44,&H00F2F2F2,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,136
Style: L,Microsoft JhengHei,28,&H003C8CF5,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,4,0,0,0,136
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
'''
ev=[f'Dialogue: 0,{at(a)},{at(b)},S,,0,0,0,,{{\\pos(960,1026)}}{cl(s)}' for a,b,s in Q]+[f'Dialogue: 0,{at(a)},{at(b)},L,,0,0,0,,{{\\pos(30,1026)}}鏡 {n}\\N{{\\fs22\\c&HB0B0B0&}}{ti}' for n,ti,a,b in T['SCN']]
open(O+'/g.ass','w',encoding='utf-8-sig').write(h+'\n'.join(ev))
inp=['-f','concat','-safe','0','-i','cut/seg/list.txt']; f=''; last='[0:v]'
for i,t in enumerate(T['TR']):
    s=t-1.45; inp+=['-framerate','10','-i','zhizha/c/trans/%04d.png']; f+=f'[{i+1}:v]format=rgba,fps=30,setpts=PTS-STARTPTS+{s:.3f}/TB[t{i}];{last}[t{i}]overlay=eof_action=pass:enable=between(t\\,{s:.3f}\\,{s+2.96:.3f})[v{i}];'; last=f'[v{i}]'
k=len(T['TR'])+1; inp+=['-i','sfx/clean.wav','-i','sfx/guide.wav']
f+=f"{last}null[a]" if W=="clean" else f"{last}scale=1728:972:flags=bicubic,pad=1920:1080:96:0:color=0x0c0a09,ass=cut/out3/g.ass,drawtext=fontfile='C\\:/Windows/Fonts/consola.ttf':text='%{{pts\\:hms}}':x=1720:y=1010:fontsize=30:fontcolor=0xB0B0B0[g]"
def enc(cq): return ['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq',str(cq),'-b:v','0','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',f"{T['total']:.3f}"]
m=['-map','[a]','-map',f'{k}:a',*enc(21)] if W=='clean' else ['-map','[g]','-map',f'{k+1}:a',*enc(24)]
r=subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f,*m,f'{O}/{W}.mp4'],capture_output=True,text=True,encoding='utf-8',errors='replace'); print(W,r.returncode,r.stderr[-1500:])
print(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,nb_read_packets,duration:format=size','-of','compact',f'{O}/{W}.mp4'],capture_output=True,text=True).stdout,'expected',T['total'],round(T['total']*30))
