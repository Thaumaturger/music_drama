const P=require('pptxgenjs'),fs=require('fs');
const K="./pptx-scripts";
const {applyTheme}=require(K+'/apply_theme.js');
const FN='Microsoft JhengHei';
const THEME={name:'Apocalypse River',headFontFace:FN,bodyFontFace:FN,colors:{dk1:'F4EBDA',lt1:'15130E',dk2:'CDBE9F',lt2:'2B261B',accent1:'F07F1E',accent2:'7FA38A',accent3:'E0B84C',accent4:'B5442B',accent5:'8FA3A8',accent6:'6B5B45',hlink:'F2A65A',folHlink:'CDBE9F'}};
const p=new P();p.layout='LAYOUT_WIDE';p.theme={headFontFace:FN,bodyFontFace:FN};p.title='現代啟示錄 越戰電影分析與賞評';p.author='施俊宇';p.lang='zh-TW';
const C=p.SchemeColor,X=.65,CW=12.03;
const num={x:12.2,y:7.0,w:.7,h:.3,fontSize:12,color:C.text2,align:'right'};
const ph=(name,type,x,y,w,h,o={},text='')=>({placeholder:{options:{name,type,x,y,w,h,margin:0,color:C.text1,...o},text}});
const title=ph('title','title',X,.5,CW,.85,{fontSize:34,bold:true,align:'left',valign:'middle'});
p.defineSlideMaster({title:'CONTENT',background:{color:C.background1},objects:[title],slideNumber:num});
p.defineSlideMaster({title:'CLIP',background:{color:'000000'},objects:[ph('title','title',1.2,.3,9.2,.5,{fontSize:20,bold:true,align:'left',valign:'middle'})]});
p.defineSlideMaster({title:'HERO',background:{path:'hero.png'},objects:[ph('title','title',X,1.1,8.6,2.3,{fontSize:46,bold:true,align:'left',valign:'top'}),ph('sub','body',X,3.55,7.2,1.1,{fontSize:20,align:'left',valign:'top'},'輸入組別與組員姓名')]});
p.defineSlideMaster({title:'ENDING',background:{path:'end.png'},objects:[ph('title','title',X,1.0,11,1.9,{fontSize:42,bold:true,align:'left',valign:'top'}),ph('sub','body',X,3.2,7,2.0,{fontSize:22,align:'left',valign:'top'})]});
const rv=[];for(let i=0;i<5;i++)rv.push(ph('m'+(i+1),'body',X+.3,1.72+i*1.04,CW-.6,.72,{fontSize:20,align:'left',valign:'middle'},`組員 ${i+1}：最喜歡或最不能接受的一個地方`));
p.defineSlideMaster({title:'REVIEWS',background:{color:C.background1},objects:[title,...Array.from({length:5},(_,i)=>({rect:{x:X,y:1.62+i*1.04,w:CW,h:.92,fill:{color:C.background2}}})),...rv],slideNumber:num});

let sec='',n=0,rk=0;const NT=JSON.parse(fs.readFileSync('../../cut/notes26.json','utf8')),TM=fs.existsSync('../../cut/times26.json')?JSON.parse(fs.readFileSync('../../cut/times26.json','utf8')):{};
const section=s=>{sec=s;p.addSection({title:s});};
const add=(m,ttl,dur,notes,o={})=>{n++;rk=0;const s=p.addSlide({masterName:m,sectionTitle:sec});s.addText(ttl,{placeholder:'title'});
 const pre=(o,d)=>{if(rk)o.objectName='R'+rk+'-'+(o.objectName||d+(++bi));return o;};
 const at=s.addText.bind(s),as=s.addShape.bind(s),ai=s.addImage.bind(s),ab=s.addTable.bind(s);
 s.addText=(x,o={})=>at(x,o.placeholder?o:pre(o,'文字'));s.addShape=(x,o={})=>as(x,pre(o,'圖形'));s.addImage=o=>ai(pre(o,'圖片'));s.addTable=(x,o)=>ab(x,pre(o,'表格'));
 s.addNotes(`【第 ${n} 頁${TM[n]?'｜影片 '+TM[n]:''}】\n${NT[n]||(o.clip?'播放電影片段，不說話。'+(notes||''):'')}`);return s;};
let bi=0;
const T=(s,x,X0,y,w,h,o={})=>s.addText(x,{x:X0,y,w,h,fontSize:20,color:C.text1,margin:0,valign:'top',isTextBox:true,...o});
const box=(s,x,y,w,h,c=C.background2)=>s.addShape(p.ShapeType.rect,{x,y,w,h,fill:{color:c},objectName:'底框'+(++bi)});
const ico=(s,k,x,y,z,alt)=>s.addImage({path:`i_${k}.png`,x,y,w:z,h:z,altText:alt,objectName:'圖示-'+alt});
const clip=(no,a,b,desc,dur,notes)=>{const s=add('CLIP',`${desc}（電影 ${a}–${b}）`,dur,notes,{clip:1});s.addImage({path:'clip_'+no+'.jpg',x:2.13,y:1.0,w:9.07,h:6.15,altText:desc+'，電影片段截圖',objectName:'片段截圖'});return s;};

const big=(s,x,y=5.55,c=C.text1,z=26)=>T(s,x,X,y,CW,.8,{fontSize:z,bold:true,valign:'middle',color:c});
const num2=(s,k,x,y,z=.62)=>s.addText(String(k),{shape:p.ShapeType.ellipse,x,y,w:z,h:z,fill:{color:C.accent1},color:C.background1,bold:true,fontSize:22,align:'center',valign:'middle',margin:0,objectName:'編號'+k});
const pic=(s,f,x,y,w,alt)=>s.addImage({path:f,x,y,w,h:w*9/16,altText:alt,objectName:'剪紙-'+alt});
section('一、開場');
clip(1,'0:00:30','0:01:30','叢林起火',60,'音樂：The Doors〈The End〉。');
{const s=add('HERO','《現代啟示錄》\n是在反戰，還是讓戰爭變好看？',30,'電影一開場就唱「結束」。這部片拍的是戰爭的瘋狂，可是畫面又美得讓人移不開眼睛。它到底是在反戰，還是讓戰爭變好看？我們今天會從故事、觀點和音樂找證據，最後給出小組的答案。');}

{const s=add('CONTENT','五個部分，回答一個問題');
 [['年代與片名','什麼時候拍的，\n為什麼叫這個名字'],['故事','跟著主角\n走一趟河'],['觀點','電影站在\n誰的角度說話'],['音樂','四首歌\n和一個聲音'],['評分','我們的分數\n和答案']].forEach((r,i)=>{rk=i+1;const w=2.23,x=X+i*(w+.22);box(s,x,1.75,w,3.15);num2(s,i+1,x+.805,2.05);T(s,r[0],x+.08,2.85,w-.16,.55,{fontSize:22,bold:true,align:'center',valign:'middle',color:C.accent3});T(s,r[1],x+.08,3.55,w-.16,1.1,{fontSize:18,align:'center',color:C.text2});});
 rk=0;big(s,'反戰，還是讓戰爭變好看？',5.45,C.accent1,36);}
section('二、出品年代與片名');
{const s=add('CONTENT','戰爭才結束四年，電影就上映了',55,'1975 年西貢淪陷，1976 年開拍，1979 年上映。那時美國人對越戰的記憶還很新。\n片子在菲律賓拍，原定五個月，最後拍了一年多，中間遇上惡劣天氣毀掉布景，男主角還心臟病發。\n它拿下坎城金棕櫚，也得到奧斯卡最佳攝影和最佳音效。');
 T(s,'1979',X,1.65,4.6,1.7,{fontSize:104,bold:true,color:C.accent1,valign:'middle'});
 T(s,'Apocalypse Now\n導演：柯波拉（Francis Ford Coppola）',X,3.45,5.4,.9,{fontSize:18,color:C.text2});
 [['金棕櫚','坎城影展最高獎'],['2 座奧斯卡','最佳攝影、最佳音效'],['147 分鐘','本報告使用的版本']].forEach((r,i)=>{box(s,6.6,1.65+i*.95,6.08,.8);T(s,r[0],6.85,1.65+i*.95,2.3,.8,{fontSize:22,bold:true,valign:'middle'});T(s,r[1],9.2,1.65+i*.95,3.3,.8,{fontSize:18,valign:'middle',color:C.text2});});
 s.addShape(p.ShapeType.line,{x:1.6,y:5.45,w:10.1,h:0,line:{color:C.accent6,width:3},objectName:'時間軸'});
 [['1975','西貢淪陷'],['1976','在菲律賓開拍'],['1977','拍攝結束'],['1979','坎城首映、上映']].forEach((r,i)=>{const x=1.6+i*(10.1/3);s.addShape(p.ShapeType.ellipse,{x:x-.14,y:5.31,w:.28,h:.28,fill:{color:i===3?C.accent1:C.text2},objectName:'年份點'+r[0]});T(s,r[0],x-1.1,4.75,2.2,.4,{align:'center',bold:true,fontSize:20});T(s,r[1],x-1.1,5.75,2.2,.4,{align:'center',fontSize:18,color:C.text2});});}
{const s=add('CONTENT','拍片現場，也像一場災難');pic(s,'st_storm.jpg',X,1.7,5.83,'颱風吹垮片場');
 [['颱風','1976 年 5 月，大片布景被毀，劇組停工'],['心臟病','男主角馬丁辛 36 歲，拍攝中倒下'],['沒準備的明星','馬龍白蘭度到場後，結局邊拍邊改']].forEach((r,i)=>{rk=i<2?1:2;const y=1.7+i*1.12;box(s,6.85,y,5.83,1.0);T(s,r[0],7.1,y+.1,5.3,.42,{fontSize:22,bold:true,color:C.accent3});T(s,r[1],7.1,y+.53,5.4,.42,{fontSize:18});});
 rk=3;big(s,'「我的電影不是關於越南，它就是越南。」',5.4,C.accent1,30);T(s,'柯波拉（My film is not about Vietnam. It is Vietnam.）',X,6.2,CW,.4,{fontSize:16,color:C.text2});}
{const s=add('CONTENT','片名有兩層意思：末日，和揭開真相',85,'Apocalypse 現在多半指世界末日，但希臘文原意是「揭開」，也是聖經《啟示錄》的書名。所以片名一面說末日就在眼前，一面說要把戰爭的真面目揭開來看。\nNow 來自六〇年代嬉皮的徽章「Nirvana Now」，意思是現在就涅槃。編劇把和平口號換成了末日。\n中文片名「啟示錄」剛好保留了這兩層意思。');
 T(s,'Apocalypse',X,1.6,8,.9,{fontSize:50,bold:true,color:C.accent1,valign:'middle'});
 [['末日','世界毀滅、秩序崩壞','對應：越往上游越混亂'],['揭開','希臘文原意，也是聖經書名','對應：拆穿戰爭的謊言']].forEach((r,i)=>{const x=X+i*4.05;box(s,x,2.7,3.85,2.05);T(s,r[0],x+.25,2.85,3.4,.6,{fontSize:28,bold:true});T(s,r[1],x+.25,3.5,3.4,.5,{fontSize:16,color:C.text2});T(s,r[2],x+.25,4.1,3.4,.45,{fontSize:18});});
 T(s,'Now',9.1,1.6,3.5,.9,{fontSize:50,bold:true,color:C.accent2,valign:'middle'});box(s,9.1,2.7,3.58,2.05);T(s,'就是現在',9.35,2.85,3.1,.6,{fontSize:28,bold:true});T(s,'不是遙遠的預言，\n是正在發生的事',9.35,3.5,3.1,1,{fontSize:18});
 T(s,[{text:'Nirvana Now',options:{color:C.accent2,bold:true}},{text:'　現在就涅槃（嬉皮徽章）',options:{color:C.text2,fontSize:18}}],X,5.4,6,.6,{fontSize:26,valign:'middle'});
 s.addShape(p.ShapeType.rightArrow,{x:6.65,y:5.5,w:.75,h:.4,fill:{color:C.accent6},objectName:'箭頭'});
 T(s,[{text:'Apocalypse Now',options:{color:C.accent1,bold:true}},{text:'　現在就末日',options:{color:C.text2,fontSize:18}}],7.7,5.4,5,.6,{fontSize:26,valign:'middle'});}
clip(2,'1:51:27','1:51:35','牆上寫著 Our motto: Apocalypse Now!',25,'片段只有 8 秒，播完把有字的畫面定格放大。可以小聲說：片名其實藏在寇茲基地的牆上，一閃就過。');

section('三、劇情簡介');
const st=[['1','基爾戈的海灘'],['2','勞軍表演'],['3','舢舨'],['4','杜隆橋'],['5','寇茲基地']];
{const s=add('CONTENT','一條河，把主角帶進戰爭的最深處',45,'威拉德上尉接到祕密任務：沿河進入柬埔寨，暗殺寇茲上校。寇茲原本是最優秀的軍官，現在脫離軍方控制，自己帶兵。\n這條河是虛構的。電影的結構很簡單：船越往上游，秩序就越少。\n（錄影時可以讓五個站依序出現。）');
 const rx=2.55,ry=1.45,rw=10.13,rh=5.2,sx=rw/1480,sy=rh/760;s.addImage({path:'river.png',x:rx,y:ry,w:rw,h:rh,altText:'河流示意圖，從出海口往上游經過五站進入柬埔寨',objectName:'河流地圖'});
 const pt=[[1130,640],[900,560],[1000,400],[640,330],[330,170]],off=[[-.6,.35,1.9,'left'],[-2.0,.2,1.65,'right'],[.4,-.2,1.6,'left'],[-.3,-.75,1.8,'left'],[-.35,.36,2.0,'left']];
 pt.forEach(([a,b],i)=>{const x=rx+a*sx,y=ry+b*sy;T(s,st[i][0],x-.25,y-.25,.5,.5,{align:'center',valign:'middle',bold:true,fontSize:20,color:C.background1});const o=off[i];T(s,st[i][1],x+o[0],y+o[1],o[2],.4,{fontSize:18,bold:true,align:o[3],valign:'middle'});});
 T(s,'出海口',11.35,5.0,1.2,.4,{fontSize:16,align:'center'});T(s,'柬埔寨',3.0,4.6,1.7,.5,{fontSize:22,color:C.text2,align:'center'});T(s,'越南',7.0,5.95,1.4,.5,{fontSize:22,color:C.text2,align:'center'});
 T(s,[{text:'任務',options:{bold:true,color:C.accent1,breakLine:true}},{text:'威拉德上尉\n暗殺寇茲上校'}],X,1.65,2.6,1.3,{fontSize:18});
 T(s,'示意圖，非實際地理',X,6.95,4,.3,{fontSize:12,color:C.text2});}
clip(3,'0:19:12','0:19:40','巡邏艇出發',30,'讓觀眾聽威拉德自己的旁白：這次要殺的是美國軍官。');
{const s=add('CONTENT','船上五個人，只有一個知道要去做什麼');
 [['威拉德','上尉','說故事的人，\n帶著祕密任務'],['菲利普','船長','照規矩做事'],['廚子','船員','紐奧良人，\n夢想當大廚'],['蘭斯','船員','加州衝浪好手'],['克林','船員','17 歲，\n紐約出生']].forEach((r,i)=>{rk=i+1;const w=2.23,x=X+i*(w+.22),c=i?C.accent2:C.accent1;box(s,x,1.7,w,3.85);s.addShape(p.ShapeType.ellipse,{x:x+.78,y:1.95,w:.67,h:.67,fill:{color:c},objectName:'頭'+i});s.addShape(p.ShapeType.round2SameRect,{x:x+.55,y:2.7,w:1.13,h:.6,fill:{color:c},objectName:'身體'+i});T(s,r[0],x+.08,3.45,w-.16,.5,{fontSize:24,bold:true,align:'center',valign:'middle'});T(s,r[1],x+.08,3.93,w-.16,.4,{fontSize:16,align:'center',color:C.accent3});T(s,r[2],x+.08,4.42,w-.16,.95,{fontSize:18,align:'center',color:C.text2});});
 rk=6;big(s,'被放上同一條船，然後一直往前開。',5.8);}
{const s=add('CONTENT','五站走下來，戰爭越來越沒有理由',110,'第一站，基爾戈中校看上那片海灘的浪，順勢攻下村子。\n第二站，兔女郎來勞軍，士兵衝上台，表演草草收場。\n第三站，船員臨檢一艘民船，因為緊張誤殺了船上的人。\n第四站，杜隆橋每天修、每天被炸，威拉德問誰是指揮官，沒有人答得出來。\n第五站，寇茲在叢林裡被當成神。\n一路上克林、船長和廚子陸續死去。');
 [['wave','為了浪頭\n攻下一個村子'],['stage','慰勞變成暴動\n表演草草收場'],['boat','例行臨檢\n變成屠殺'],['bridge','每天修、每天炸\n找不到指揮官'],['temple','軍官被當成神\n規則只剩他']].forEach((r,i)=>{const w=2.23,x=X+i*(w+.22);box(s,x,1.7,w,3.6);ico(s,r[0],x+.565,2.0,1.1,st[i][1]);T(s,`${i+1}　${st[i][1]}`,x+.08,3.35,w-.16,.5,{fontSize:18,bold:true,align:'center',valign:'middle',color:C.accent3});T(s,r[1],x+.08,4.0,w-.16,1.4,{fontSize:18,align:'center'});});
 T(s,'秩序',X,5.75,1,.45,{fontSize:18,color:C.accent2,bold:true,valign:'middle'});s.addShape(p.ShapeType.rightArrow,{x:1.6,y:5.81,w:10.1,h:.33,fill:{color:C.accent6},objectName:'秩序到混亂'});T(s,'混亂',11.88,5.75,.8,.45,{fontSize:18,color:C.accent1,bold:true,align:'right',valign:'middle'});}
clip(11,'1:28:04','1:28:33','杜隆橋：誰是指揮官？');
{const s=add('CONTENT','杜隆橋：每天修、每天炸，沒有人在指揮');
 rk=1;box(s,X,1.7,5.83,2.95);T(s,'威拉德',X+.35,1.9,5,.45,{fontSize:18,bold:true,color:C.accent3});T(s,'「知道這裡的指揮官是誰？」',X+.35,2.32,5.2,.6,{fontSize:24,bold:true});T(s,'士兵',X+.35,3.2,5,.45,{fontSize:18,bold:true,color:C.accent3});T(s,'「知道。」（轉身走開）',X+.35,3.62,5.2,.6,{fontSize:24,bold:true});
 rk=2;box(s,6.85,1.7,5.83,2.95);T(s,'他說的是誰？',7.2,1.9,5,.55,{fontSize:22,bold:true,color:C.accent1});T(s,['上帝','他自己','根本沒有人'].map((v,j)=>({text:v,options:{bullet:true,breakLine:j<2}})),7.2,2.65,5,1.8,{fontSize:22,paraSpaceAfter:10});
 rk=3;ico(s,'bridge',X,5.1,1.15,'橋');s.addShape(p.ShapeType.rightArrow,{x:2.05,y:5.5,w:.7,h:.36,fill:{color:C.accent6},objectName:'箭頭1'});ico(s,'fire',3.0,5.1,1.15,'爆炸');s.addShape(p.ShapeType.rightArrow,{x:4.4,y:5.5,w:.7,h:.36,fill:{color:C.accent6},objectName:'箭頭2'});ico(s,'bridge',5.35,5.1,1.15,'橋');T(s,'天天重複一件沒有用的事',6.85,5.1,5.83,1.15,{fontSize:26,bold:true,valign:'middle'});}
clip(4,'1:18:58','1:20:06','注意：含槍擊與傷者畫面',70,'開播前先口頭提醒觀眾。從槍擊之後開始，到威拉德開槍之後結束。');
{const s=add('CONTENT','他還沒見到寇茲，就已經開始像寇茲',40,'船長想照規定送傷者去醫院，威拉德不想耽誤任務，直接開槍。\n他沒有生氣，也沒有猶豫。這是全片的轉折：他要去殺一個冷血的人，自己卻先變得冷血。');
 [['船員','有人受傷，就該送醫',C.accent2,'照規則救人，\n即使剛剛是他們開的槍'],['威拉德','任務優先，直接開槍',C.accent1,'不生氣、不猶豫，\n只看結果']].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,2.75);T(s,r[0],x+.35,1.9,5,.5,{fontSize:20,bold:true,color:r[2]});T(s,r[1],x+.35,2.45,5.2,.6,{fontSize:26,bold:true});T(s,r[3],x+.35,3.25,5.2,1,{fontSize:18,color:C.text2});});
 rk=2;T(s,'「只看結果」正是寇茲的邏輯。',X,5.05,CW,.6,{fontSize:28,bold:true});T(s,'追殺的人和被追殺的人，開始用同一種方式思考。',X,5.75,CW,.5,{fontSize:20,color:C.text2});}
{const s=add('CONTENT','任務完成了，卻沒有人覺得勝利',45,'威拉德趁祭典殺了寇茲。寇茲的信徒向他跪下，等於把王位交給他。他沒有接受，丟下武器，帶著蘭斯離開。\n寇茲死前只說了「恐怖」。電影沒有告訴我們威拉德回家後會怎麼樣。');
 [['1','殺了寇茲','祭典的夜裡，\n任務完成'],['2','群眾跪下','他們準備把他\n當成下一個神'],['3','帶蘭斯離開','放下武器，\n拒絕王位']].forEach((r,i)=>{const x=X+i*4.2;box(s,x,1.8,3.63,2.5);s.addText(r[0],{shape:p.ShapeType.ellipse,x:x+.3,y:2.05,w:.62,h:.62,fill:{color:C.accent1},color:C.background1,bold:true,fontSize:20,align:'center',valign:'middle',margin:0,objectName:'步驟'+r[0]});T(s,r[1],x+1.1,2.05,2.4,.62,{fontSize:24,bold:true,valign:'middle'});T(s,r[2],x+.3,3.0,3.1,1.3,{fontSize:20,color:C.text2});if(i<2)s.addShape(p.ShapeType.rightArrow,{x:x+3.72,y:2.87,w:.4,h:.36,fill:{color:C.accent6},objectName:'箭頭'+i});});
 T(s,'「恐怖」',X,4.85,3.2,.9,{fontSize:44,bold:true,color:C.accent1,valign:'middle'});T(s,'寇茲的最後一句話，原著裡的寇茲也是這樣說',3.95,4.85,8.7,.9,{fontSize:20,valign:'middle'});}

{const s=add('CONTENT','空心人：外表完整，裡面是空的');pic(s,'st_hollow.jpg',X,1.7,5.83,'胸口裝滿稻草的空心人');
 [['1899','《黑暗之心》','有人來宣布寇茲的死訊'],['1925','艾略特〈空心人〉','詩的開頭引用那句死訊'],['1979','《現代啟示錄》','寇茲親口讀這首詩']].forEach((r,i)=>{rk=i<2?1:3;const y=1.7+i*1.12;box(s,6.85,y,5.83,1.0);T(s,r[0],7.1,y,1.1,1.0,{fontSize:24,bold:true,color:C.accent1,valign:'middle'});T(s,r[1],8.3,y+.1,4.2,.42,{fontSize:22,bold:true});T(s,r[2],8.3,y+.53,4.2,.42,{fontSize:18,color:C.text2});});
 rk=3;big(s,'他看穿了謊言，卻找不到東西來填補。',5.45,C.accent3,30);}
section('四、敘事觀點');
{const s=add('CONTENT','我們只聽得到威拉德的聲音',50,'全片用威拉德的第一人稱旁白。我們跟他一起讀寇茲的檔案，也跟他一起懷疑：軍方說寇茲瘋了，那為了衝浪去炸村子的人算正常嗎？\n這種寫法讓批評很有說服力，因為是美國軍人自己在懷疑。但代價是，我們只看得到美國人的內心。');
 rk=1;box(s,X,1.7,5.83,2.95);rk=2;box(s,6.85,1.7,5.83,2.95);rk=1;
 T(s,'聽得到',X+.35,1.9,5,.55,{fontSize:24,bold:true,color:C.accent2});T(s,[{text:'威拉德讀檔案時的想法',options:{bullet:true,breakLine:true}},{text:'他對軍方命令的懷疑',options:{bullet:true,breakLine:true}},{text:'他對寇茲越來越深的好奇',options:{bullet:true}}],X+.35,2.6,5.2,2.3,{fontSize:20,paraSpaceAfter:12});
 rk=2;T(s,'聽不到',7.2,1.9,5,.55,{fontSize:24,bold:true,color:C.accent1});T(s,[{text:'村民為什麼留下來',options:{bullet:true,breakLine:true}},{text:'舢舨上的女子想說什麼',options:{bullet:true,breakLine:true}},{text:'越共怎麼看這場戰爭',options:{bullet:true}}],7.2,2.6,5.2,2.3,{fontSize:20,paraSpaceAfter:12});
 T(s,'觀點是美國軍人的自我懷疑，不是越南人的控訴。',X,5.15,CW,.6,{fontSize:24,bold:true});}
{const s=add('CONTENT','骨架來自一本寫殖民的小說',55,'故事改編自康拉德 1899 年的小說《黑暗之心》。原著寫馬洛沿剛果河去找象牙商寇茲。\n把它搬到越南，等於把美國參戰放進歐洲殖民的歷史裡看：帶著「文明」的名義進去，最後露出野蠻的是自己。');
 const h=(x)=>({text:x,options:{bold:true,color:C.background1,fill:{color:C.accent1}}}),c=(x,b)=>({text:x,options:{fill:{color:C.background2},color:b?C.text2:C.text1,bold:!!b}});
 s.addTable([[h(''),h('《黑暗之心》1899'),h('《現代啟示錄》1979')],[c('地點',1),c('非洲剛果河'),c('越南到柬埔寨的河')],[c('主角',1),c('船長馬洛'),c('上尉威拉德')],[c('要找的人',1),c('象牙商寇茲'),c('上校寇茲')],[c('任務',1),c('把寇茲帶回來'),c('把寇茲殺掉')],[c('背後的力量',1),c('歐洲殖民'),c('美國參戰')]],{x:X,y:1.7,w:CW,colW:[2.43,4.8,4.8],rowH:.62,fontSize:20,valign:'middle',border:{type:'solid',pt:2,color:C.background1},margin:[.05,.2,.05,.2],objectName:'原著對照表'});
 T(s,'帶著「文明」的名義進去，最後露出野蠻的是自己。',X,5.75,CW,.6,{fontSize:24,bold:true});}
{const s=add('CONTENT','這本小說，自己也被批評過');
 [['阿契貝（奈及利亞作家），1975 年演講',C.accent1,'非洲只是背景','非洲人沒有被當成完整的人'],['反對他的學者',C.accent2,'小說在批判殖民','主角的偏見，不等於作者的偏見']].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,2.75);T(s,r[0],x+.35,1.9,5.2,.5,{fontSize:20,bold:true,color:r[1]});T(s,r[2],x+.35,2.5,5.2,.7,{fontSize:30,bold:true});T(s,r[3],x+.35,3.35,5.2,.6,{fontSize:20,color:C.text2});});
 rk=3;T(s,'同樣的問題，也可以拿來問電影：',X,4.95,CW,.5,{fontSize:20,color:C.text2});big(s,'越南是故事的主題，還是美國人發瘋的布景？',5.5,C.accent3,32);}
clip(5,'0:49:10','0:50:05','基爾戈談汽油彈',55);
{const s=add('CONTENT','「聞起來像勝利」：他不覺得自己可怕');
 [['wave','衝浪'],['fire','烤肉'],['radio','音樂']].forEach((r,i)=>{rk=1;const x=X+i*4.15;box(s,x,1.7,3.73,2.5);ico(s,r[0],x+.35,2.3,1.3,r[1]);T(s,r[1],x+1.95,2.3,1.7,1.3,{fontSize:32,bold:true,valign:'middle'});});
 rk=3;big(s,'「總有一天，戰爭會結束。」',4.75,C.accent1,38);T(s,'別人等這一天，他好像有點捨不得。',X,5.65,CW,.5,{fontSize:22,color:C.text2});}
{const s=add('CONTENT','同樣在殺人，為什麼一個是英雄，一個要被暗殺？',40,'基爾戈在槍林彈雨中叫士兵去衝浪，他是英雄。寇茲用自己的方法打仗，軍方要他死。\n兩個人都殘忍。差別在於，基爾戈還替軍方維持體面，寇茲把殘忍直接攤開來。');
 const h=(x,k)=>({text:x,options:{bold:true,color:C.background1,fill:{color:k}}}),c=(x,b)=>({text:x,options:{fill:{color:C.background2},color:b?C.text2:C.text1,bold:!!b}});
 s.addTable([[h('',C.accent6),h('基爾戈中校',C.accent3),h('寇茲上校',C.accent1)],[c('做了什麼',1),c('為了海灘攻下村子'),c('不聽命令，自己開戰')],[c('怎麼說',1),c('把轟炸說成勝利'),c('承認自己在做恐怖的事')],[c('軍方的態度',1),c('放任他繼續帶兵'),c('派人祕密暗殺')]],{x:X,y:1.7,w:CW,colW:[2.43,4.8,4.8],rowH:.8,fontSize:20,valign:'middle',border:{type:'solid',pt:2,color:C.background1},margin:[.05,.2,.05,.2],objectName:'兩位軍官對照表'});
 T(s,'差別不在殺了多少人，而在有沒有替軍方保住面子。',X,5.6,CW,.6,{fontSize:24,bold:true});}
clip(6,'2:18:24','2:18:38','寇茲錄下最後的話',15);
{const s=add('CONTENT','電影真正要反的，是謊言',30,'寇茲說，軍方教年輕人投彈燒人，卻不准他們在飛機上寫髒話。\n柯波拉也說過，這部片可以算反戰，但更像是「反謊言」。可怕的不只是殺人，還有把殺人包裝成正當的事。',{cont:true});
 [['fire','投彈燒人','可以'],['radio','在飛機上寫髒話','不可以']].forEach((r,i)=>{const x=X+i*6.2;box(s,x,1.7,5.83,2.2);ico(s,r[0],x+.35,2.15,1.3,r[1]);T(s,r[1],x+2,2.0,3.6,.6,{fontSize:22});T(s,r[2],x+2,2.6,3.6,.9,{fontSize:42,bold:true,color:i?C.accent1:C.accent2,valign:'middle'});});
 T(s,'比起反戰，更是「反謊言」',X,4.5,CW,.9,{fontSize:38,bold:true,color:C.accent3,valign:'middle'});T(s,'柯波拉的說法（大意）：可怕的是文化能把殘殺說成合乎道德。',X,5.45,CW,.5,{fontSize:20,color:C.text2});}
{const s=add('CONTENT','它批評戰爭，也讓戰爭看起來很壯觀',65,'說它反戰，因為殺戮沒有目的，指揮系統混亂，沒有人真的贏。\n說它美化戰爭，因為直升機、火焰和音樂組合起來太震撼，觀眾會覺得熱血。\n柯波拉 2019 年受訪時自己也說，它不算反戰片，因為反戰片不應該讓戰爭顯得光榮。');
 [['像反戰片',C.accent2,['殺戮沒有目的','找不到誰在指揮','任務完成也沒有勝利']],['像在美化戰爭',C.accent1,['直升機場面太壯觀','音樂讓攻擊變得熱血','基爾戈很有魅力']]].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,3.1);T(s,r[0],x+.35,1.9,5,.6,{fontSize:26,bold:true,color:r[1]});T(s,r[2].map((v,j)=>({text:v,options:{bullet:true,breakLine:j<2}})),x+.35,2.7,5.2,1.9,{fontSize:20,paraSpaceAfter:10});});
 rk=3;T(s,[{text:'導演自己的答案：',options:{bold:true,color:C.accent3}},{text:'反戰片不該讓戰爭顯得光榮，而這部片可能做了這件事。'}],X,5.3,CW,.6,{fontSize:22});T(s,'《衛報》2019 年訪談，Yahoo 轉述（大意）',X,5.95,CW,.35,{fontSize:14,color:C.text2});}
{const s=add('CONTENT','同樣的畫面，有人看到屠殺，有人看到動力');
 [['楚浮（法國導演），1973 年','沒看過真正的反戰片','每部戰爭片，最後都變成替戰爭說話。',C.accent2],['《鍋蓋頭》，2003 年回憶錄','出征前看越戰片打氣','美國陸戰隊員的親身經歷，\n片單裡就有《現代啟示錄》。',C.accent1]].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.7,5.83,3.0);T(s,r[0],x+.35,1.95,5.2,.45,{fontSize:20,bold:true,color:r[3]});T(s,r[1],x+.35,2.5,5.3,.7,{fontSize:28,bold:true,valign:'middle'});T(s,r[2],x+.35,3.35,5.2,1.1,{fontSize:20,color:C.text2});});
 rk=3;big(s,'反不反戰，也要看坐在台下的是誰。',5.3,C.accent3,32);}
{const s=add('CONTENT','越南人在畫面裡，卻不在故事裡',70,'片中的越南人有學生、村民、船上的家庭，但幾乎沒有台詞，也沒有名字。\n越裔作家阮越清肯定這是重要的作品，但他在小說《同情者》裡寫了一段情節來批評它。\n我們上課的《西貢小姐》也有一樣的問題：女主角雖然是越南人，故事還是由西方人來寫。所以要問：越南的故事，是誰在講？');
 [['學生','直升機來之前，\n只出現幾秒'],['村民','在爆炸裡奔跑，\n沒有名字'],['舢舨上的女子','受傷了，\n沒有說話的機會']].forEach((r,i)=>{const x=X+i*2.42;box(s,x,1.7,2.22,3.0);s.addShape(p.ShapeType.ellipse,{x:x+.81,y:1.95,w:.6,h:.6,line:{color:C.text2,width:2.5,dashType:'dash'},fill:{color:C.background2},objectName:'頭'+i});s.addShape(p.ShapeType.round2SameRect,{x:x+.61,y:2.62,w:1.0,h:.5,line:{color:C.text2,width:2.5,dashType:'dash'},fill:{color:C.background2},objectName:'身體'+i});T(s,r[0],x+.05,3.25,2.12,.45,{fontSize:18,bold:true,align:'center'});T(s,r[1],x+.05,3.75,2.12,.8,{fontSize:16,align:'center',color:C.text2});});
 T(s,'《同情者》',8.2,1.7,4.48,.5,{fontSize:22,bold:true,color:C.accent3});T(s,'越裔作家阮越清肯定本片重要，也用小說情節批評它。',8.2,2.2,4.48,.9,{fontSize:18});
 T(s,'《西貢小姐》',8.2,3.35,4.48,.5,{fontSize:22,bold:true,color:C.accent3});T(s,'主角是越南人，但故事仍由西方創作者來寫。',8.2,3.85,4.48,.9,{fontSize:18});
 T(s,'越南的故事，是誰在講？',X,5.35,CW,.8,{fontSize:34,bold:true,color:C.accent1,valign:'middle'});}

section('五、配樂與畫面');
{const s=add('CONTENT','四首歌，說出四種戰爭的樣子',35,'這部片很少用音樂告訴你該難過。它放的是大家熟悉的歌，配上戰場的畫面，讓你覺得哪裡不對勁。\n接下來聽四個例子。');
 [['reel','華格納〈女武神的騎行〉','直升機攻擊村莊','武器'],['radio','滾石樂團〈Satisfaction〉','在戰區滑水、跳舞','麻木'],['stage','〈Suzie Q〉','兔女郎勞軍','消費'],['fire','The Doors〈The End〉','叢林起火、寇茲之死','死亡']].forEach((r,i)=>{const y=1.65+i*1.22;box(s,X,y,CW,1.06);ico(s,r[0],X+.2,y+.13,.8,r[1]);T(s,r[1],X+1.3,y,4.7,1.06,{fontSize:20,bold:true,valign:'middle'});T(s,r[2],6.75,y,3.6,1.06,{fontSize:20,valign:'middle',color:C.text2});T(s,r[3],10.6,y,1.8,1.06,{fontSize:28,bold:true,valign:'middle',align:'right',color:C.accent1});});}
clip(7,'0:38:05','0:40:05','華格納與直升機',120,'整份報告最重要的片段，完整播完。先確認音質和音量。');
{const L=JSON.parse(fs.readFileSync('loud.json')).valk,v=L[1].slice(8,68);const s=add('CONTENT','音樂一停，我們才站到越南人那一邊',75,'這首音樂是角色自己用錄音機放的，用來嚇村民，所以它就是武器。\n女武神在北歐神話裡負責挑選戰死的人。美軍放這首歌，等於把自己當成神。\n請看音量圖。鏡頭切到村莊時，音量突然掉下來，只剩下安靜的學校。這幾秒我們站在村民這一邊。接著音樂慢慢回來，我們知道他們要來了。\n（講到「掉下來」時，真的停一秒。）\n圖表數據：從雲端影片量出的音量，每 2 秒一點，用相對音量呈現。');
 const mx=Math.max(...v);const lab=v.map((_,i)=>{const q=L[0]+16+i*2;return `${Math.floor(q/60)}:${String(q%60).padStart(2,'0')}`;});
 s.addChart(p.charts.AREA,[{name:'相對音量（dB）',labels:lab,values:v.map(z=>Math.round((z-mx)*10)/10+35)}],{x:X,y:1.95,w:8.1,h:4.25,chartColors:[C.accent1],chartColorsOpacity:85,catAxisLabelFontFace:'+mn-lt',valAxisLabelFontFace:'+mn-lt',catAxisLabelColor:C.text2,catAxisLabelFontSize:14,catAxisLabelFrequency:15,catAxisTickMarkSkip:15,valAxisHidden:true,valAxisMinVal:0,valAxisMaxVal:46,catAxisMajorTickMark:'none',valGridLine:{style:'none'},catGridLine:{style:'none'},showLegend:false,altText:'片段音量變化圖，39 分 24 秒切到村莊時音量驟降',objectName:'音量圖'});
 T(s,'片段音量變化（橫軸為電影時間）',X,1.5,8.1,.4,{fontSize:16,color:C.text2});
 T(s,'39:24 切到村莊，音量驟降',4.2,2.0,3.5,.4,{fontSize:18,bold:true,align:'center',valign:'middle'});s.addShape(p.ShapeType.line,{x:5.95,y:2.45,w:0,h:2.0,line:{color:C.text1,width:2,dashType:'dash',endArrowType:'triangle'},objectName:'指向村莊'});
 [['錄音機','音樂是角色放的，它就是武器'],['直升機','美軍像女武神，決定誰會死'],['村莊','安靜的幾秒，換成村民的處境']].forEach((r,i)=>{const y=1.65+i*1.5;box(s,9.05,y,3.63,1.3);T(s,r[0],9.27,y+.12,3.2,.4,{fontSize:20,bold:true,color:C.accent3});T(s,r[1],9.27,y+.54,3.25,.7,{fontSize:18});});
 T(s,'音量由影片檔測得，每 2 秒一點',X,6.3,8.1,.3,{fontSize:12,color:C.text2});}
{const s=add('CONTENT','同一首曲子，馬換成了直升機');
 [['1915','《一個國家的誕生》','三 K 黨騎馬衝鋒','片中把他們拍成英雄',X],['1979','《現代啟示錄》','直升機攻擊村莊','鏡頭轉向被攻擊的人',7.3]].forEach((r,i)=>{rk=i+1;box(s,r[4],1.75,5.38,3.0);T(s,r[0],r[4]+.35,1.95,4.7,.8,{fontSize:44,bold:true,color:i?C.accent1:C.text2,valign:'middle'});T(s,r[1],r[4]+.35,2.8,4.8,.5,{fontSize:22,bold:true,color:C.accent3});T(s,r[2],r[4]+.35,3.35,4.8,.5,{fontSize:22});T(s,r[3],r[4]+.35,3.9,4.8,.5,{fontSize:18,color:C.text2});if(i)s.addShape(p.ShapeType.rightArrow,{x:6.24,y:3.02,w:.85,h:.45,fill:{color:C.accent6},objectName:'往後'});});
 rk=3;big(s,'它讓我們熱血，也讓我們發現熱血有多危險。',5.35,C.text1,28);}
clip(8,'0:23:18','0:24:03','船上的〈Satisfaction〉',45);
{const s=add('CONTENT','把戰場當成度假，是一種麻木',30,'克林跟著廣播跳舞，蘭斯在船後面滑水，看起來像暑假。\n歌在唱「不滿足」。他們的快樂是真的，但請看 23:53：旁邊有兩個當地人划著小船、載著腳踏車，下一秒水花就打過去，船上沒有人在意。');
 ico(s,'radio',X,1.9,1.9,'收音機');T(s,'船上',3.1,1.75,4,.5,{fontSize:22,bold:true,color:C.accent3});T(s,'流行歌、跳舞、滑水\n像在放暑假',3.1,2.3,4.3,1.2,{fontSize:22});
 ico(s,'boat',7.2,1.9,1.9,'小船');T(s,'旁邊的小船',9.6,1.75,3,.5,{fontSize:22,bold:true,color:C.accent1});T(s,'當地人載著腳踏車，\n水花直接打過去',9.6,2.3,3.1,1.2,{fontSize:22});
 box(s,X,4.45,CW,1.5);T(s,'歌裡唱的是「不滿足」。戰爭沒有給他們意義，只好用娛樂填滿。',X+.4,4.45,CW-.8,1.5,{fontSize:24,bold:true,valign:'middle'});}
clip(9,'1:03:10','1:03:45','勞軍表演與〈Suzie Q〉',35);
{const s=add('CONTENT','勞軍舞台和「夢土」，都把女人當成娛樂',40,'電影的勞軍舞台，和《西貢小姐》一開始的夢土酒吧很像：燈光、音樂、士兵，還有被觀看的女人。\n差別在於，電影停在士兵的慾望；《西貢小姐》讓吧女自己唱出想離開的心情。');
 [['stage','《現代啟示錄》','勞軍舞台','兔女郎從天而降，\n表演完就飛走','我們看到的是：士兵的慾望',C.accent1],['moon','《西貢小姐》','夢土（Dreamland）','吧女留在西貢，\n等一張離開的簽證','我們聽到的是：她們想離開的心情',C.accent2]].forEach((r,i)=>{const x=X+i*6.2;box(s,x,1.7,5.83,4.4);ico(s,r[0],x+.35,2.0,1.2,r[2]);T(s,r[1],x+1.8,2.0,3.8,.5,{fontSize:20,color:C.text2});T(s,r[2],x+1.8,2.5,3.9,.6,{fontSize:26,bold:true});T(s,r[3],x+.35,3.55,5.1,1.1,{fontSize:20});T(s,r[4],x+.35,5.1,5.2,.6,{fontSize:20,bold:true,color:r[5]});});}
{const s=add('CONTENT','同樣是直升機，一架來，一架走');
 [['st_heli.jpg','《現代啟示錄》：美國人來了','我們常跟著美軍，從空中往下看',C.accent1,'直升機群'],['st_evac.jpg','《西貢小姐》：美國人走了','我們站在地上，看著它離開',C.accent2,'直升機離開大使館']].forEach((r,i)=>{rk=i+1;const x=X+i*6.2;box(s,x,1.6,5.83,4.0);pic(s,r[0],x+.62,1.75,4.6,r[4]);T(s,r[1],x+.3,4.45,5.3,.5,{fontSize:22,bold:true,color:r[3]});T(s,r[2],x+.3,4.98,5.3,.45,{fontSize:18});});
 rk=3;big(s,'不管來或走，留下來承受的都是越南人。',5.85,C.text1,28);}
clip(10,'2:18:35','2:19:10','〈The End〉再次響起',35,'一定要在 2:19:10 前切掉，後面是真的宰殺水牛。');
{const s=add('CONTENT','同一首歌開頭又結尾，戰爭繞了一圈',45,'〈The End〉在電影開頭配著燒起來的叢林，結尾又配著寇茲的死。故事走了一整條河，又回到同一首歌。\n結尾把殺寇茲和殺牛祭典剪在一起，威拉德的任務變成一場儀式：舊的王死了，新的王隨時可以補上。');
 [['開頭','叢林起火','威拉德在旅館裡等任務',X],['結尾','寇茲之死','威拉德完成任務離開',8.45]].forEach(r=>{box(s,r[3],2.0,4.23,2.5);T(s,r[0],r[3]+.3,2.15,3.6,.45,{fontSize:18,color:C.text2});T(s,r[1],r[3]+.3,2.6,3.6,.65,{fontSize:30,bold:true});T(s,r[2],r[3]+.3,3.45,3.7,.8,{fontSize:18});});
 s.addShape(p.ShapeType.rightArrow,{x:5.1,y:2.3,w:3.13,h:.4,fill:{color:C.accent1},objectName:'往結尾'});T(s,'〈The End〉',5.1,2.85,3.13,.7,{fontSize:24,bold:true,align:'center',valign:'middle',color:C.accent1});s.addShape(p.ShapeType.leftArrow,{x:5.1,y:3.75,w:3.13,h:.4,fill:{color:C.accent1},objectName:'回開頭'});
 T(s,'殺人和祭典剪在一起，任務變成儀式。',X,5.1,CW,.6,{fontSize:26,bold:true});T(s,'舊的王死了，新的王隨時可以補上。',X,5.75,CW,.5,{fontSize:20,color:C.text2});}

{const s=add('CONTENT','螺旋槳的聲音，把旅館和戰場接在一起');
 [['先聽到','黑畫面裡，\n螺旋槳聲先出現'],['再看到','叢林起火，\n直升機飛過'],['分不清','房間的吊扇，\n轉成同一種聲音']].forEach((r,i)=>{rk=1;const x=X+i*4.2;box(s,x,1.8,3.63,2.4);T(s,r[0],x+.3,2.0,3.1,.6,{fontSize:28,bold:true,color:C.accent3,valign:'middle'});T(s,r[1],x+.3,2.8,3.1,1.2,{fontSize:20});if(i<2)s.addShape(p.ShapeType.rightArrow,{x:x+3.72,y:2.82,w:.4,h:.36,fill:{color:C.accent6},objectName:'箭頭'+i});});
 T(s,'威拉德人在旅館，腦袋還在戰場。',X,4.6,CW,.6,{fontSize:26,bold:true});
 rk=2;T(s,[{text:'華特莫屈（Walter Murch）',options:{bold:true,color:C.accent1}},{text:'　第一個在電影裡掛名「聲音設計」的人，本片得到奧斯卡最佳音效'}],X,5.5,CW,.6,{fontSize:20});}

section('六、評分與結論');
{const s=add('CONTENT','本組評分（每項滿分 10 分）');
 [['影像',9,'隨便停一格都像一張畫'],['聲音與音樂',10,'音樂一停，比爆炸還有力'],['故事',8,'結構清楚，後段節奏偏慢'],['觀點',8,'敢懷疑自己，但只站在美國這邊'],['越南人的呈現',5,'一直在畫面裡，卻沒有機會說話']].forEach((r,i)=>{rk=i+1;const y=1.65+i*.82;box(s,X,y,CW,.72);T(s,r[0],X+.25,y,2.3,.72,{fontSize:20,bold:true,valign:'middle'});s.addShape(p.ShapeType.rect,{x:3.35,y:y+.23,w:3.6,h:.26,fill:{color:C.accent6},objectName:'底條'+i});s.addShape(p.ShapeType.rect,{x:3.35,y:y+.23,w:.36*r[1],h:.26,fill:{color:i===4?C.accent4:C.accent1},objectName:'分數條'+i});T(s,String(r[1]),7.1,y,.7,.72,{fontSize:26,bold:true,align:'center',valign:'middle',color:C.accent3});T(s,r[2],8.0,y,4.6,.72,{fontSize:18,valign:'middle'});});
 rk=6;T(s,[{text:'平均 8 分',options:{bold:true,color:C.accent1}},{text:'　★★★★☆',options:{color:C.accent3}}],X,5.95,CW,.75,{fontSize:34,valign:'middle'});}
{const s=add('CONTENT','留給大家的三個問題');
 ['如果把直升機那段的音樂拿掉，你還會覺得壯觀嗎？','如果由舢舨上的女子來說這個故事，會從哪裡開始？','每天在手機上看到戰爭畫面，是更了解戰爭，還是更習慣戰爭？'].forEach((r,i)=>{rk=i+1;const y=1.75+i*1.55;box(s,X,y,CW,1.35);num2(s,i+1,X+.35,y+.335,.68);T(s,r,X+1.4,y,CW-1.8,1.35,{fontSize:24,bold:true,valign:'middle'});});}
{const s=add('ENDING','它拆穿了戰爭的謊言，\n自己卻也被戰爭的壯觀吸引',30,'回到一開始的問題：反戰，還是讓戰爭變好看？\n我們的答案是：兩個都是。它讓我們看到戰爭的謊言，也讓我們發現，自己看直升機那一段時有多興奮。\n（這是暫定結論，請照小組討論修改。）');s.addText('反戰，還是讓戰爭變好看？兩個都是。\n看到自己為攻擊場面興奮，也是一種揭開。',{placeholder:'sub'});}
{const s=add('CONTENT','參考資料');
 const lk=(x,u,b=true)=>({text:x,options:{hyperlink:{url:u},breakLine:b}});
 T(s,[lk('Wikipedia：Apocalypse Now、Heart of Darkness、The Hollow Men','https://en.wikipedia.org/wiki/Apocalypse_Now'),lk('Wikipedia：Miss Saigon、Ride of the Valkyries、Walter Murch','https://en.wikipedia.org/wiki/Miss_Saigon'),lk('Wikipedia：An Image of Africa（阿契貝的演講）','https://en.wikipedia.org/wiki/An_Image_of_Africa'),lk('Wikipedia：Jarhead（book）、Jarhead（film）','https://en.wikipedia.org/wiki/Jarhead_(book)'),lk('Quote Investigator：楚浮談反戰片（1973 年訪談）','https://quoteinvestigator.com/2025/04/12/antiwar-film/'),lk('Yahoo：柯波拉談本片不是反戰片（轉述《衛報》）','https://www.yahoo.com/now/francis-ford-coppola-declares-that-apocalypse-now-is-not-an-antiwar-movie-110403856.html'),lk('Film Comment：Whose Apocalypse Now?','https://filmcomment.com/blog/feeling-seen-whose-apocalypse-now'),{text:'電影片段：《現代啟示錄》（1979），課程雲端 147 分鐘版',options:{}}],X,1.65,CW,4.0,{fontSize:18,paraSpaceAfter:9});
 T(s,'AI 使用說明：企劃、講稿初稿、資料查詢、投影片、插圖、剪紙動畫（Blender）、音效與影片剪輯，\n由 AI（Claude）協助製作；旁白為電腦語音。',X,5.95,CW,.85,{fontSize:16,color:C.text2});}

(async()=>{const f='deck26.pptx';await p.writeFile({fileName:f});await applyTheme(f,THEME);console.log('slides',n);})();
