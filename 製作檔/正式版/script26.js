const D=require('docx'),fs=require('fs'),J=JSON.parse(fs.readFileSync('../cut/script26.json','utf8'));
const F={ascii:'Calibri',hAnsi:'Calibri',eastAsia:'Microsoft JhengHei',cs:'Calibri'},{Paragraph:P,TextRun:T,Table,TableRow,TableCell,WidthType:W,ExternalHyperlink:L}=D;
const t=(x,o={})=>new T({text:x,font:F,...o}),p=(c,o={})=>new P({children:Array.isArray(c)?c:[t(c)],...o});
const mm=s=>s<60?`${s} 秒`:`${Math.floor(s/60)} 分 ${s%60} 秒`;
const bd={style:D.BorderStyle.SINGLE,size:4,color:'C9C2B4'},BD={top:bd,bottom:bd,left:bd,right:bd};
const tbl=(w,rows)=>new Table({columnWidths:w,width:{size:w.reduce((a,b)=>a+b),type:W.DXA},rows:rows.map((r,i)=>new TableRow({tableHeader:i===0,cantSplit:true,children:r.map((c,j)=>new TableCell({width:{size:w[j],type:W.DXA},borders:BD,margins:{top:70,bottom:70,left:110,right:110},shading:i===0?{type:D.ShadingType.CLEAR,fill:'8A3D12',color:'auto'}:undefined,children:[new P({spacing:{after:0},children:Array.isArray(c)?c:[t(c,{size:21,bold:i===0,color:i===0?'FFFFFF':'222222'})]})]}))}))});
const h=(n,o)=>({run:{font:F,...o},paragraph:n});
const c=[];
c.push(p([t('《現代啟示錄》小組報告講稿')],{heading:D.HeadingLevel.TITLE}));
c.push(p('配合 26 分鐘正式版影片。時間是影片時間，鏡號和投影片頁碼相同。錄旁白時照著每一鏡的起訖時間念，句子可以換成自己習慣的說法。'));
c.push(p('段落與長度',{heading:D.HeadingLevel.HEADING_1}));
c.push(tbl([2500,2200,1500,1900,1538],[['段落','影片時間','鏡號','說話時間','字數'],...J.secs.map(s=>[s.name,s.time,s.pages,mm(s.talk),String(s.chars)]),['合計','0:00–26:00','1–44',mm(J.secs.reduce((a,s)=>a+s.talk,0)),String(J.secs.reduce((a,s)=>a+s.chars,0))]]));
c.push(p('說話時間以影片裡的電腦語音計算，不含電影片段。',{spacing:{before:80,after:160}}));
c.push(p('交件前請小組確認',{heading:D.HeadingLevel.HEADING_1}));
[['結論（鏡 43）：','「兩個都是」是照報告論點擬的草稿，請確認全組同意。'],['組員姓名與分工：','影片和投影片都沒有放，需要的話再加。']].forEach(r=>c.push(p([t(r[0],{bold:true}),t(r[1])],{numbering:{reference:'b',level:0},spacing:{after:80}})));
c.push(p('AI 使用說明',{heading:D.HeadingLevel.HEADING_1}));
c.push(p('企劃、講稿初稿、資料查詢、投影片、插圖、剪紙動畫（Blender）、音效與影片剪輯，由 AI（Claude）協助製作；旁白為電腦語音。小組改寫或重錄之後，請照實際情況修改這段。'));
let sec='';
J.shots.forEach(s=>{ if(s.sec!==sec){sec=s.sec;c.push(p(sec,{heading:D.HeadingLevel.HEADING_1,pageBreakBefore:s.n===1}));}
 c.push(p([t(`鏡 ${s.n}　${s.title}`),t(`　${s.time}`,{bold:false,color:'8A3D12',size:22})],{heading:D.HeadingLevel.HEADING_2}));
 c.push(p([t('畫面：'+s.vis,{size:20,color:'666666'})],{spacing:{after:60},keepNext:true}));
 if(s.clip) c.push(p([t(`播放電影片段，不說話：${s.clip[0]}（電影 ${s.clip[1]}${s.clip[2]?'，音樂：'+s.clip[2]:''}）`,{size:22,italics:false,color:'8A3D12'})],{spacing:{after:100}}));
 s.paras.forEach((x,i)=>c.push(p([t(x,{size:25})],{spacing:{after:90,line:350},keepLines:true})));
 if(!s.paras.length&&!s.clip) c.push(p([t('不說話，播放參考資料和片尾動畫。',{size:22,color:'8A3D12'})]));
});
c.push(p('內容出處',{heading:D.HeadingLevel.HEADING_1,pageBreakBefore:true}));
c.push(p('講稿裡的史實和引述依下列資料核對。引述是中文大意，不是逐字翻譯。'));
const a=(x,u)=>new L({link:u,children:[new T({text:x,font:F,size:21,style:'Hyperlink'})]}),z=x=>t(x,{size:21});
const w='https://en.wikipedia.org/wiki/';
c.push(tbl([800,4838,4000],[['鏡','內容','出處'],
['4–6',[z('開拍、上映、獎項；颱風、心臟病發、白蘭度沒準備；柯波拉「它就是越南」；片名來自嬉皮徽章')],[a('Wikipedia：Apocalypse Now',w+'Apocalypse_Now')]],
['10',[z('船員的背景')],[a('Wikipedia：Apocalypse Now',w+'Apocalypse_Now')]],
['12–15',[z('杜隆橋的對話、藏小狗的情節')],[z('課程雲端 147 分鐘版的畫面與字幕')]],
['17',[z('寇茲讀〈空心人〉；詩的開頭引用《黑暗之心》')],[a('Wikipedia：The Hollow Men',w+'The_Hollow_Men')]],
['18',[z('旁白由麥可赫爾在拍攝後補寫')],[a('Wikipedia：Apocalypse Now',w+'Apocalypse_Now'),z('、'),a('NPR：Michael Herr','https://www.npr.org/sections/thetwo-way/2016/06/24/483412772/michael-herr-whose-vietnam-war-reporting-became-iconic-dies-at-76')]],
['19–20',[z('原著小說；阿契貝 1975 年演講，以及反對他的意見')],[a('Wikipedia：Heart of Darkness',w+'Heart_of_Darkness'),z('、'),a('An Image of Africa',w+'An_Image_of_Africa')]],
['25',[z('柯波拉說本片更像「反謊言」')],[a('Wikipedia：Apocalypse Now',w+'Apocalypse_Now')]],
['26',[z('柯波拉 2019 年談反戰片')],[a('Yahoo（轉述《衛報》）','https://www.yahoo.com/now/francis-ford-coppola-declares-that-apocalypse-now-is-not-an-antiwar-movie-110403856.html')]],
['27',[z('楚浮 1973 年的說法')],[a('Quote Investigator','https://quoteinvestigator.com/2025/04/12/antiwar-film/')]],
['27',[z('《鍋蓋頭》作者出征前看越戰片；電影版的歡呼場面')],[a('Mother Jones','https://www.motherjones.com/media/2005/11/jarhead/'),z('、'),a('PopMatters','https://www.popmatters.com/jarhead-2005-2496251875.html'),z('、'),a('Wikipedia：Jarhead',w+'Jarhead_(book)')]],
['28',[z('阮越清與《同情者》；片中越南人的呈現')],[a('Wikipedia：Apocalypse Now',w+'Apocalypse_Now'),z('、'),a('Film Comment','https://filmcomment.com/blog/feeling-seen-whose-apocalypse-now')]],
['32',[z('《一個國家的誕生》用〈女武神的騎行〉')],[a('Wikipedia：Ride of the Valkyries',w+'Ride_of_the_Valkyries')]],
['37',[z('《西貢小姐》的直升機場面')],[a('Wikipedia：Miss Saigon',w+'Miss_Saigon')]],
['40',[z('莫屈與「聲音設計」掛名；吊扇和螺旋槳聲')],[a('Wikipedia：Walter Murch',w+'Walter_Murch'),z('、'),a('CineMontage','https://cinemontage.org/walter-murch-apocalypse-now/')]]]));
const doc=new D.Document({creator:'施俊宇',title:'《現代啟示錄》小組報告講稿',
 styles:{default:{document:{run:{font:F,size:23},paragraph:{spacing:{after:120,line:320}}},title:h({spacing:{before:0,after:160},keepNext:true},{size:40,bold:true,color:'8A3D12'}),heading1:h({spacing:{before:320,after:120},keepNext:true,outlineLevel:0},{size:30,bold:true,color:'8A3D12'}),heading2:h({spacing:{before:240,after:50},keepNext:true,outlineLevel:1},{size:25,bold:true,color:'222222'})}},
 numbering:{config:[{reference:'b',levels:[{level:0,format:D.LevelFormat.BULLET,text:'•',alignment:D.AlignmentType.LEFT,style:{paragraph:{indent:{left:420,hanging:240}}}}]}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},footers:{default:new D.Footer({children:[new P({alignment:D.AlignmentType.CENTER,children:[new T({font:F,size:18,color:'666666',children:[D.PageNumber.CURRENT]})]})]})},children:c}]});
D.Packer.toBuffer(doc).then(b=>{fs.writeFileSync('script26.docx',b);console.log('ok',b.length)});
