import re
s=open('build/ppt/deck.js',encoding='utf-8').read()
head,rest=s.split("section('一、開場');",1); rest="section('一、開場');"+rest
# notes come from the video script; object names carry the reveal step
a=head.index("let t=0,sec=''"); b=head.index("const T=(s,x")
head=head[:a]+'''let sec='',n=0,rk=0;const NT=JSON.parse(fs.readFileSync('../../cut/notes26.json','utf8')),TM=fs.existsSync('../../cut/times26.json')?JSON.parse(fs.readFileSync('../../cut/times26.json','utf8')):{};
const section=s=>{sec=s;p.addSection({title:s});};
const add=(m,ttl,dur,notes,o={})=>{n++;rk=0;const s=p.addSlide({masterName:m,sectionTitle:sec});s.addText(ttl,{placeholder:'title'});
 const pre=(o,d)=>{if(rk)o.objectName='R'+rk+'-'+(o.objectName||d+(++bi));return o;};
 const at=s.addText.bind(s),as=s.addShape.bind(s),ai=s.addImage.bind(s),ab=s.addTable.bind(s);
 s.addText=(x,o={})=>at(x,o.placeholder?o:pre(o,'文字'));s.addShape=(x,o={})=>as(x,pre(o,'圖形'));s.addImage=o=>ai(pre(o,'圖片'));s.addTable=(x,o)=>ab(x,pre(o,'表格'));
 s.addNotes(`【第 ${n} 頁${TM[n]?'｜影片 '+TM[n]:''}】\\n${NT[n]||(o.clip?'播放電影片段，不說話。'+(notes||''):'')}`);return s;};
let bi=0;
'''+head[b:].replace('let bi=0;','')
head=re.sub(r"const clip=\(.*",lambda m:"const clip=(no,a,b,desc,dur,notes)=>{const s=add('CLIP',`${desc}（電影 ${a}–${b}）`,dur,notes,{clip:1});s.addImage({path:'clip_'+no+'.jpg',x:2.13,y:1.0,w:9.07,h:6.15,altText:desc+'，電影片段截圖',objectName:'片段截圖'});return s;};",head)
R=[]
def rep(a,b,c=1):
    global rest; assert rest.count(a)==c,(rest.count(a),a); rest=rest.replace(a,b)
for i,k in enumerate('①②③④⑤⑥⑦⑧⑨⑩',1): rep(f"clip('{k}'",f"clip({i}")
# reveal steps on existing pages
rep("[['像反戰片',C.accent2,","T;[['像反戰片',C.accent2,"); rep(".forEach((r,i)=>{const x=X+i*6.2;box(s,x,1.7,5.83,3.1);",".forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,3.1);"); rep(" T(s,[{text:'導演自己的答案：'"," rk=3;T(s,[{text:'導演自己的答案：'")
rep(" box(s,X,1.7,5.83,2.95);box(s,6.85,1.7,5.83,2.95);"," rk=1;box(s,X,1.7,5.83,2.95);rk=2;box(s,6.85,1.7,5.83,2.95);rk=1;"); rep(" T(s,'聽不到'"," rk=2;T(s,'聽不到'")
rep("['威拉德','任務優先，直接開槍',C.accent1,'不生氣、不猶豫，\\n只看結果']].forEach((r,i)=>{","['威拉德','任務優先，直接開槍',C.accent1,'不生氣、不猶豫，\\n只看結果']].forEach((r,i)=>{rk=i+1;"); rep(" T(s,'「只看結果」正是寇茲的邏輯。'"," rk=2;T(s,'「只看結果」正是寇茲的邏輯。'")
H='''const big=(s,x,y=5.55,c=C.text1,z=26)=>T(s,x,X,y,CW,.8,{fontSize:z,bold:true,valign:'middle',color:c});
const num2=(s,k,x,y,z=.62)=>s.addText(String(k),{shape:p.ShapeType.ellipse,x,y,w:z,h:z,fill:{color:C.accent1},color:C.background1,bold:true,fontSize:22,align:'center',valign:'middle',margin:0,objectName:'編號'+k});
const pic=(s,f,x,y,w,alt)=>s.addImage({path:f,x,y,w,h:w*9/16,altText:alt,objectName:'剪紙-'+alt});
'''
N3='''
{const s=add('CONTENT','五個部分，回答一個問題');
 [['年代與片名','什麼時候拍的，\\n為什麼叫這個名字'],['故事','跟著主角\\n走一趟河'],['觀點','電影站在\\n誰的角度說話'],['音樂','四首歌\\n和一個聲音'],['評分','我們的分數\\n和答案']].forEach((r,i)=>{rk=i+1;const w=2.23,x=X+i*(w+.22);box(s,x,1.75,w,3.15);num2(s,i+1,x+.805,2.05);T(s,r[0],x+.08,2.85,w-.16,.55,{fontSize:22,bold:true,align:'center',valign:'middle',color:C.accent3});T(s,r[1],x+.08,3.55,w-.16,1.1,{fontSize:18,align:'center',color:C.text2});});
 rk=0;big(s,'反戰，還是讓戰爭變好看？',5.45,C.accent1,36);}
'''
N5='''
{const s=add('CONTENT','拍片現場，也像一場災難');pic(s,'st_storm.jpg',X,1.7,5.83,'颱風吹垮片場');
 [['颱風','1976 年 5 月，大片布景被毀，劇組停工'],['心臟病','男主角馬丁辛 36 歲，拍攝中倒下'],['沒準備的明星','馬龍白蘭度到場後，結局邊拍邊改']].forEach((r,i)=>{rk=i<2?1:2;const y=1.7+i*1.12;box(s,6.85,y,5.83,1.0);T(s,r[0],7.1,y+.1,5.3,.42,{fontSize:22,bold:true,color:C.accent3});T(s,r[1],7.1,y+.53,5.4,.42,{fontSize:18});});
 rk=3;big(s,'「我的電影不是關於越南，它就是越南。」',5.4,C.accent1,30);T(s,'柯波拉（My film is not about Vietnam. It is Vietnam.）',X,6.2,CW,.4,{fontSize:16,color:C.text2});}
'''
N10='''
{const s=add('CONTENT','船上五個人，只有一個知道要去做什麼');
 [['威拉德','上尉','說故事的人，\\n帶著祕密任務'],['菲利普','船長','照規矩做事'],['廚子','船員','紐奧良人，\\n夢想當大廚'],['蘭斯','船員','加州衝浪好手'],['克林','船員','17 歲，\\n紐約出生']].forEach((r,i)=>{rk=i+1;const w=2.23,x=X+i*(w+.22),c=i?C.accent2:C.accent1;box(s,x,1.7,w,3.85);s.addShape(p.ShapeType.ellipse,{x:x+.78,y:1.95,w:.67,h:.67,fill:{color:c},objectName:'頭'+i});s.addShape(p.ShapeType.round2SameRect,{x:x+.55,y:2.7,w:1.13,h:.6,fill:{color:c},objectName:'身體'+i});T(s,r[0],x+.08,3.45,w-.16,.5,{fontSize:24,bold:true,align:'center',valign:'middle'});T(s,r[1],x+.08,3.93,w-.16,.4,{fontSize:16,align:'center',color:C.accent3});T(s,r[2],x+.08,4.42,w-.16,.95,{fontSize:18,align:'center',color:C.text2});});
 rk=6;big(s,'被放上同一條船，然後一直往前開。',5.8);}
'''
N13='''
clip(11,'1:28:04','1:28:33','杜隆橋：誰是指揮官？');
{const s=add('CONTENT','杜隆橋：每天修、每天炸，沒有人在指揮');
 rk=1;box(s,X,1.7,5.83,2.95);T(s,'威拉德',X+.35,1.9,5,.45,{fontSize:18,bold:true,color:C.accent3});T(s,'「知道這裡的指揮官是誰？」',X+.35,2.32,5.2,.6,{fontSize:24,bold:true});T(s,'士兵',X+.35,3.2,5,.45,{fontSize:18,bold:true,color:C.accent3});T(s,'「知道。」（轉身走開）',X+.35,3.62,5.2,.6,{fontSize:24,bold:true});
 rk=2;box(s,6.85,1.7,5.83,2.95);T(s,'他說的是誰？',7.2,1.9,5,.55,{fontSize:22,bold:true,color:C.accent1});T(s,['上帝','他自己','根本沒有人'].map((v,j)=>({text:v,options:{bullet:true,breakLine:j<2}})),7.2,2.65,5,1.8,{fontSize:22,paraSpaceAfter:10});
 rk=3;ico(s,'bridge',X,5.1,1.15,'橋');s.addShape(p.ShapeType.rightArrow,{x:2.05,y:5.5,w:.7,h:.36,fill:{color:C.accent6},objectName:'箭頭1'});ico(s,'fire',3.0,5.1,1.15,'爆炸');s.addShape(p.ShapeType.rightArrow,{x:4.4,y:5.5,w:.7,h:.36,fill:{color:C.accent6},objectName:'箭頭2'});ico(s,'bridge',5.35,5.1,1.15,'橋');T(s,'天天重複一件沒有用的事',6.85,5.1,5.83,1.15,{fontSize:26,bold:true,valign:'middle'});}
'''
N17='''
{const s=add('CONTENT','空心人：外表完整，裡面是空的');pic(s,'st_hollow.jpg',X,1.7,5.83,'胸口裝滿稻草的空心人');
 [['1899','《黑暗之心》','有人來宣布寇茲的死訊'],['1925','艾略特〈空心人〉','詩的開頭引用那句死訊'],['1979','《現代啟示錄》','寇茲親口讀這首詩']].forEach((r,i)=>{rk=i<2?1:3;const y=1.7+i*1.12;box(s,6.85,y,5.83,1.0);T(s,r[0],7.1,y,1.1,1.0,{fontSize:24,bold:true,color:C.accent1,valign:'middle'});T(s,r[1],8.3,y+.1,4.2,.42,{fontSize:22,bold:true});T(s,r[2],8.3,y+.53,4.2,.42,{fontSize:18,color:C.text2});});
 rk=3;big(s,'他看穿了謊言，卻找不到東西來填補。',5.45,C.accent3,30);}
'''
N20='''
{const s=add('CONTENT','這本小說，自己也被批評過');
 [['阿契貝（奈及利亞作家），1975 年演講',C.accent1,'非洲只是背景','非洲人沒有被當成完整的人'],['反對他的學者',C.accent2,'小說在批判殖民','主角的偏見，不等於作者的偏見']].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,2.75);T(s,r[0],x+.35,1.9,5.2,.5,{fontSize:20,bold:true,color:r[1]});T(s,r[2],x+.35,2.5,5.2,.7,{fontSize:30,bold:true});T(s,r[3],x+.35,3.35,5.2,.6,{fontSize:20,color:C.text2});});
 rk=3;T(s,'同樣的問題，也可以拿來問電影：',X,4.95,CW,.5,{fontSize:20,color:C.text2});big(s,'越南是故事的主題，還是美國人發瘋的布景？',5.5,C.accent3,32);}
'''
N22='''
{const s=add('CONTENT','「聞起來像勝利」：他不覺得自己可怕');
 [['wave','衝浪'],['fire','烤肉'],['radio','音樂']].forEach((r,i)=>{rk=1;const x=X+i*4.15;box(s,x,1.7,3.73,2.5);ico(s,r[0],x+.35,2.3,1.3,r[1]);T(s,r[1],x+1.95,2.3,1.7,1.3,{fontSize:32,bold:true,valign:'middle'});});
 rk=3;big(s,'「總有一天，戰爭會結束。」',4.75,C.accent1,38);T(s,'別人等這一天，他好像有點捨不得。',X,5.65,CW,.5,{fontSize:22,color:C.text2});}
'''
N27='''
{const s=add('CONTENT','同樣的畫面，有人看到屠殺，有人看到動力');
 [['楚浮（法國導演），1973 年','沒看過真正的反戰片','每部戰爭片，最後都變成替戰爭說話。',C.accent2],['《鍋蓋頭》，2003 年回憶錄','出征前看越戰片打氣','美國陸戰隊員的親身經歷，\\n片單裡就有《現代啟示錄》。',C.accent1]].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,3.0);T(s,r[0],x+.35,1.95,5.2,.45,{fontSize:20,bold:true,color:r[3]});T(s,r[1],x+.35,2.5,5.3,.7,{fontSize:28,bold:true,valign:'middle'});T(s,r[2],x+.35,3.35,5.2,1.1,{fontSize:20,color:C.text2});});
 rk=3;big(s,'反不反戰，也要看坐在台下的是誰。',5.3,C.accent3,32);}
'''
N32='''
{const s=add('CONTENT','同一首曲子，馬換成了直升機');
 [['1915','《一個國家的誕生》','三 K 黨騎馬衝鋒','片中把他們拍成英雄',X],['1979','《現代啟示錄》','直升機攻擊村莊','鏡頭轉向被攻擊的人',7.3]].forEach((r,i)=>{rk=i+1;box(s,r[4],1.75,5.38,3.0);T(s,r[0],r[4]+.35,1.95,4.7,.8,{fontSize:44,bold:true,color:i?C.accent1:C.text2,valign:'middle'});T(s,r[1],r[4]+.35,2.8,4.8,.5,{fontSize:22,bold:true,color:C.accent3});T(s,r[2],r[4]+.35,3.35,4.8,.5,{fontSize:22});T(s,r[3],r[4]+.35,3.9,4.8,.5,{fontSize:18,color:C.text2});if(i)s.addShape(p.ShapeType.rightArrow,{x:6.24,y:3.02,w:.85,h:.45,fill:{color:C.accent6},objectName:'往後'});});
 rk=3;big(s,'它讓我們熱血，也讓我們發現熱血有多危險。',5.35,C.text1,28);}
'''
N37='''
{const s=add('CONTENT','同樣是直升機，一架來，一架走');
 [['st_heli.jpg','《現代啟示錄》：美國人來了','我們常跟著美軍，從空中往下看',C.accent1,'直升機群'],['st_evac.jpg','《西貢小姐》：美國人走了','我們站在地上，看著它離開',C.accent2,'直升機離開大使館']].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.6,5.83,4.0);pic(s,r[0],x+.62,1.75,4.6,r[4]);T(s,r[1],x+.3,4.45,5.3,.5,{fontSize:22,bold:true,color:r[3]});T(s,r[2],x+.3,4.98,5.3,.45,{fontSize:18});});
 rk=3;big(s,'不管來或走，留下來承受的都是越南人。',5.85,C.text1,28);}
'''
N40='''
{const s=add('CONTENT','螺旋槳的聲音，把旅館和戰場接在一起');
 [['先聽到','黑畫面裡，\\n螺旋槳聲先出現'],['再看到','叢林起火，\\n直升機飛過'],['分不清','房間的吊扇，\\n轉成同一種聲音']].forEach((r,i)=>{rk=1;const x=X+i*4.2;box(s,x,1.8,3.63,2.4);T(s,r[0],x+.3,2.0,3.1,.6,{fontSize:28,bold:true,color:C.accent3,valign:'middle'});T(s,r[1],x+.3,2.8,3.1,1.2,{fontSize:20});if(i<2)s.addShape(p.ShapeType.rightArrow,{x:x+3.72,y:2.82,w:.4,h:.36,fill:{color:C.accent6},objectName:'箭頭'+i});});
 T(s,'威拉德人在旅館，腦袋還在戰場。',X,4.6,CW,.6,{fontSize:26,bold:true});
 rk=2;T(s,[{text:'華特莫屈（Walter Murch）',options:{bold:true,color:C.accent1}},{text:'　第一個在電影裡掛名「聲音設計」的人，本片得到奧斯卡最佳音效'}],X,5.5,CW,.6,{fontSize:20});}
'''
N41='''
{const s=add('CONTENT','本組評分（每項滿分 10 分）');
 [['影像',9,'隨便停一格都像一張畫'],['聲音與音樂',10,'音樂一停，比爆炸還有力'],['故事',8,'結構清楚，後段節奏偏慢'],['觀點',8,'敢懷疑自己，但只站在美國這邊'],['越南人的呈現',5,'一直在畫面裡，卻沒有機會說話']].forEach((r,i)=>{rk=i+1;const y=1.65+i*.82;box(s,X,y,CW,.72);T(s,r[0],X+.25,y,2.3,.72,{fontSize:20,bold:true,valign:'middle'});s.addShape(p.ShapeType.rect,{x:3.35,y:y+.23,w:3.6,h:.26,fill:{color:C.accent6},objectName:'底條'+i});s.addShape(p.ShapeType.rect,{x:3.35,y:y+.23,w:.36*r[1],h:.26,fill:{color:i===4?C.accent4:C.accent1},objectName:'分數條'+i});T(s,String(r[1]),7.1,y,.7,.72,{fontSize:26,bold:true,align:'center',valign:'middle',color:C.accent3});T(s,r[2],8.0,y,4.6,.72,{fontSize:18,valign:'middle'});});
 rk=6;T(s,[{text:'平均 8 分',options:{bold:true,color:C.accent1}},{text:'　★★★★☆',options:{color:C.accent3}}],X,5.95,CW,.75,{fontSize:34,valign:'middle'});}
{const s=add('CONTENT','留給大家的三個問題');
 ['如果把直升機那段的音樂拿掉，你還會覺得壯觀嗎？','如果由舢舨上的女子來說這個故事，會從哪裡開始？','每天在手機上看到戰爭畫面，是更了解戰爭，還是更習慣戰爭？'].forEach((r,i)=>{rk=i+1;const y=1.75+i*1.55;box(s,X,y,CW,1.35);num2(s,i+1,X+.35,y+.335,.68);T(s,r,X+1.4,y,CW-1.8,1.35,{fontSize:24,bold:true,valign:'middle'});});}
'''
def after(anchor_start,new):   # insert before the statement that starts with this text
    global rest; assert rest.count(anchor_start)==1,(rest.count(anchor_start),anchor_start); rest=rest.replace(anchor_start,new.strip('\n')+'\n'+anchor_start)
after("section('二、出品年代與片名');",N3)
after("{const s=add('CONTENT','片名有兩層意思",N5)
after("{const s=add('CONTENT','五站走下來",N10)
after("clip(4,",N13)
after("section('四、敘事觀點');",N17)
after("clip(5,",N20)
after("{const s=add('CONTENT','同樣在殺人",N22)
after("{const s=add('CONTENT','越南人在畫面裡",N27)
after("clip(8,",N32)
after("clip(10,",N37)
i=rest.index("section('六、小組評分與評價');"); j=rest.index("{const s=add('ENDING'"); rest=rest[:i]+N40.strip('\n')+"\n\nsection('六、評分與結論');"+N41+rest[j:]
k=rest.index("{const s=add('CONTENT','參考資料與分工'"); rest=rest[:k]+'''{const s=add('CONTENT','參考資料');
 const lk=(x,u,b=true)=>({text:x,options:{hyperlink:{url:u},breakLine:b}});
 T(s,[lk('Wikipedia：Apocalypse Now、Heart of Darkness、The Hollow Men','https://en.wikipedia.org/wiki/Apocalypse_Now'),lk('Wikipedia：Miss Saigon、Ride of the Valkyries、Walter Murch','https://en.wikipedia.org/wiki/Miss_Saigon'),lk('Wikipedia：An Image of Africa（阿契貝的演講）','https://en.wikipedia.org/wiki/An_Image_of_Africa'),lk('Wikipedia：Jarhead（book）、Jarhead（film）','https://en.wikipedia.org/wiki/Jarhead_(book)'),lk('Quote Investigator：楚浮談反戰片（1973 年訪談）','https://quoteinvestigator.com/2025/04/12/antiwar-film/'),lk('Yahoo：柯波拉談本片不是反戰片（轉述《衛報》）','https://www.yahoo.com/now/francis-ford-coppola-declares-that-apocalypse-now-is-not-an-antiwar-movie-110403856.html'),lk('Film Comment：Whose Apocalypse Now?','https://filmcomment.com/blog/feeling-seen-whose-apocalypse-now'),{text:'電影片段：《現代啟示錄》（1979），課程雲端 147 分鐘版',options:{}}],X,1.65,CW,4.0,{fontSize:18,paraSpaceAfter:9});
 T(s,'AI 使用說明：企劃、講稿初稿、資料查詢、投影片、插圖、剪紙動畫（Blender）、音效與影片剪輯，\\n由 AI（Claude）協助製作；旁白為電腦語音。',X,5.95,CW,.85,{fontSize:16,color:C.text2});}

(async()=>{const f='deck26.pptx';await p.writeFile({fileName:f});await applyTheme(f,THEME);console.log('slides',n);})();
'''
rest=rest.replace("T;[['像反戰片'","[['像反戰片'")
rep("[c('背後的力量',1)","[c('任務',1),c('把寇茲帶回來'),c('把寇茲殺掉')],[c('背後的力量',1)"); rep("colW:[2.43,4.8,4.8],rowH:.68","colW:[2.43,4.8,4.8],rowH:.62")
rest=rest.replace("這條農河","這條河")
rest=rest; head=head.replace(",ph('film','media',1.2,.95,10.93,6.15,{color:C.text2,align:'center'},'在這裡插入剪好的電影片段')",'')
open('build/ppt/deck26.js','w',encoding='utf-8').write(head+H+rest)
