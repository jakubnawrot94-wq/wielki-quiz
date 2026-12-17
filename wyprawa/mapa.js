/* Pergaminowa mapa (tło pod etapami), rysowana kodem */
let MB=null;
function mapBase(){if(MB)return MB;let a=7;const r=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 const f=n=>Math.round(n*10)/10,P=p=>p.map(q=>f(q[0])+" "+f(q[1])).join(" L");
 const inP=(x,y,pg)=>{let c=false;for(let i=0,j=pg.length-1;i<pg.length;j=i++){const[xi,yi]=pg[i],[xj,yj]=pg[j];if((yi>y)!=(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c}return c};
 let s=`<defs><radialGradient id="mepa" cx="50%" cy="45%" r="78%"><stop offset="0" stop-color="#f7ecd3"/><stop offset=".7" stop-color="#ead7ad"/><stop offset="1" stop-color="#c8a86c"/></radialGradient><filter id="meru"><feTurbulence baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .15  0 0 0 .07 0"/><feComposite in2="SourceGraphic" operator="in"/></filter><linearGradient id="mesea" x1="0" x2="1"><stop offset="0" stop-color="#8fb3bb"/><stop offset="1" stop-color="#b7cfcf"/></linearGradient><radialGradient id="melava"><stop offset="0" stop-color="#ffb347"/><stop offset=".4" stop-color="#e2461b" stop-opacity=".7"/><stop offset="1" stop-color="#7a1a0a" stop-opacity="0"/></radialGradient></defs>`;
 s+=`<rect width="1000" height="640" rx="18" fill="url(#mepa)"/><rect width="1000" height="640" rx="18" fill="#000" filter="url(#meru)"/>`;
 /* regiony (delikatne plamy) */
 const sm=pg=>{const m=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2],n=pg.length;let d="M"+f(m(pg[n-1],pg[0])[0])+" "+f(m(pg[n-1],pg[0])[1]);for(let i=0;i<n;i++){const q=m(pg[i],pg[(i+1)%n]);d+=` Q${f(pg[i][0])} ${f(pg[i][1])} ${f(q[0])} ${f(q[1])}`}return d+"Z"};
 const reg=(pg,c,o)=>s+=`<path d="${sm(pg)}" fill="${c}" opacity="${o}"/>`;
 reg([[146,212],[214,204],[234,240],[210,278],[156,272],[134,240]],"#8fae5a",.3); /* Shire */
 reg([[470,440],[600,430],[650,440],[690,500],[620,512],[480,508]],"#cdb85e",.32); /* Rohan */
 reg([[410,548],[700,532],[740,560],[700,598],[560,592],[420,590]],"#9fb36a",.28); /* Gondor */
 reg([[780,402],[880,398],[985,396],[986,500],[986,600],[880,604],[784,604],[778,500]],"#5a3a2a",.36); /* Mordor */
 reg([[790,420],[900,414],[935,470],[905,515],[820,515],[792,480]],"#2e1a12",.3); /* Gorgoroth */
 /* morza */
 const W=[[0,0],[42,0],[36,50],[48,100],[38,150],[54,178],[88,188],[116,200],[96,212],[58,228],[46,262],[56,300],[74,340],[96,378],[124,418],[150,448],[188,478],[228,502],[268,520],[312,538],[346,556],[372,584],[402,596],[436,588],[476,580],[520,586],[566,580],[608,590],[640,606],[662,624],[672,640],[0,640]];
 s+=`<path d="M${P(W)}Z" fill="url(#mesea)" stroke="#5f7f86" stroke-width="1.6"/>`;
 for(let k=1;k<4;k++)s+=`<path d="M${P(W.slice(1,-1).map(([x,y])=>[x-k*6,y+k*4]))}" fill="none" stroke="#5f7f86" stroke-width=".8" opacity="${.5-k*.12}"/>`;



 const RH=[[900,270],[948,262],[975,290],[960,330],[915,338],[892,305]];
 s+=`<path d="M${P(RH)}Z" fill="url(#mesea)" stroke="#5f7f86" stroke-width="1.4"/>`;
 for(let i=0;i<9;i++){const x=6+(i%2)*8,y=40+i*66+(i==3?24:0);s+=`<path d="M${x} ${y} q6 -5 12 0 t12 0" stroke="#4d6f77" stroke-width="1.3" fill="none" opacity=".55"/>`}
 /* rzeki: [punkty, szer. start, szer. koniec] */
 const RV=[
  [[[612,58],[622,100],[620,160],[612,230],[604,300],[598,350],[612,395],[640,420],[652,450],[662,478],[690,505],[728,516],[738,545],[722,575],[694,596],[664,614]],1.4,5],
  [[[256,120],[250,170],[244,210],[236,250],[230,290],[214,330],[180,380],[150,404],[126,416]],1,3],
  [[[448,160],[440,200],[420,232],[396,262],[360,292],[320,330],[280,380],[240,430],[210,470],[196,482]],.8,2.6],
  [[[520,330],[545,345],[575,355],[598,352]],.6,1.6],
  [[[505,452],[490,475],[460,494],[420,506],[372,520],[330,540]],.7,2],
  [[[585,470],[600,452],[625,440],[645,432]],.6,1.6],
  [[[560,430],[600,420],[630,415],[640,420]],.5,1.4],
  [[[846,74],[862,140],[880,210],[905,282]],.7,2]];
 RV.forEach(([pt,w0,w1])=>{for(let i=1;i<pt.length;i++){const w=w0+(w1-w0)*i/(pt.length-1),p0=pt[i-1],p1=pt[i];s+=`<path d="M${f(p0[0])} ${f(p0[1])} L${f(p1[0])} ${f(p1[1])}" stroke="#5e8ea6" stroke-width="${f(w)}" stroke-linecap="round" fill="none"/>`}});
 /* bagna */
 for(let i=0;i<16;i++){const x=700+r()*46,y=370+r()*32;s+=`<path d="M${f(x)} ${f(y)} h9 M${f(x+2)} ${f(y-3)} v-4 M${f(x+5)} ${f(y-3)} v-6 M${f(x+8)} ${f(y-3)} v-3" stroke="#5c6a4a" stroke-width="1" opacity=".7"/>`}
 /* drogi */
 s+=`<path d="M116 208 C140 222 190 226 236 230 S330 226 370 222 S430 214 452 206" stroke="#7a5a3a" stroke-width="1.4" stroke-dasharray="5 4" fill="none" opacity=".6"/>`;
 s+=`<path d="M490 500 C520 504 545 506 570 505 S650 512 706 518" stroke="#7a5a3a" stroke-width="1.4" stroke-dasharray="5 4" fill="none" opacity=".6"/>`;
 s+=`<path d="M300 232 C330 300 380 360 440 420 S490 450 505 448" stroke="#7a5a3a" stroke-width="1.2" stroke-dasharray="3 5" fill="none" opacity=".45"/>`;
 /* elementy z sortowaniem wg y: góry, wzgórza, drzewa */
 const it=[];
 const mt=(x,y,h)=>{const w=h*.85,tx=x+(r()-.5)*h*.25;it.push([y,`<path d="M${f(x-w)} ${f(y)} L${f(tx)} ${f(y-h)} L${f(x+w)} ${f(y)}Z" fill="#b29a72" stroke="#4e3c28" stroke-width="1.1" stroke-linejoin="round"/><path d="M${f(tx)} ${f(y-h)} L${f(x+w)} ${f(y)} L${f(x+w*.25)} ${f(y)}Z" fill="#7d6648" opacity=".85"/><path d="M${f(tx)} ${f(y-h)} L${f(tx+h*.17)} ${f(y-h*.68)} L${f(tx+h*.04)} ${f(y-h*.74)} L${f(tx-h*.12)} ${f(y-h*.62)}Z" fill="#fbf7ee"/>`])};
 const range=(pts,step,h0,h1,spread)=>{for(let i=1;i<pts.length;i++){const[x0,y0]=pts[i-1],[x1,y1]=pts[i],d=Math.hypot(x1-x0,y1-y0),n=Math.max(1,Math.round(d/step));for(let k=0;k<n;k++){const t=k/n,x=x0+(x1-x0)*t,y=y0+(y1-y0)*t;for(let m=0;m<(spread>8?2:1);m++)mt(x+(r()-.5)*spread,y+(r()-.5)*spread*.6,h0+r()*(h1-h0))}}};
 range([[492,34],[496,90],[488,150],[492,210],[500,270],[498,330],[504,390],[508,428]],12,14,24,11); /* Góry Mgliste */
 range([[86,34],[94,90],[104,150],[110,170]],11,10,17,8);range([[112,248],[104,300],[96,350],[92,400]],11,10,17,8); /* Góry Błękitne */
 range([[412,540],[450,534],[490,524],[530,528],[570,534],[610,538],[650,536],[680,528],[698,516]],11,13,22,12); /* Białe Góry */ range([[512,42],[556,46],[598,44],[640,40],[680,38]],12,8,14,6); /* Góry Szare */ range([[900,86],[930,82],[960,88]],10,8,12,5); /* Żelazne Wzgórza */
 range([[770,400],[820,398],[870,400],[920,396],[970,398]],12,11,18,8); /* Góry Popielne */
 range([[770,412],[766,460],[770,500],[766,540],[772,580],[778,600]],11,11,18,8); /* Góry Cienia */
 range([[790,604],[840,606],[890,604],[930,600]],12,10,16,7); s+=`<ellipse cx="905" cy="560" rx="38" ry="13" fill="url(#mesea)" stroke="#5f7f86" stroke-width="1.2"/>`; /* Nurn */
 range([[620,402],[640,398],[660,404]],8,7,10,6); /* Emyn Muil */
 mt(840,64,30);mt(820,62,14);mt(858,66,13); /* Samotna Góra */
 const hill=(x,y,w)=>it.push([y,`<path d="M${f(x-w)} ${f(y)} Q${f(x)} ${f(y-w*.9)} ${f(x+w)} ${f(y)}" fill="#cdb58a" stroke="#6a5236" stroke-width="1.1"/>`]);
 [[262,256,9],[276,262,8],[290,256,7],[364,216,11],[430,186,7],[340,190,7],[170,170,8],[185,165,7]].forEach(([x,y,w])=>hill(x,y,w));
 const tree=(x,y,c,sz)=>it.push([y,`<path d="M${f(x)} ${f(y)} v3" stroke="#4a3520" stroke-width="1.2"/><path d="M${f(x-sz)} ${f(y)} a${sz} ${sz} 0 1 1 ${f(sz*2)} 0z" fill="${c}" stroke="#23331a" stroke-width=".8"/>`]);
 const pine=(x,y,c,sz)=>it.push([y,`<path d="M${f(x)} ${f(y-sz*2.2)} L${f(x+sz)} ${f(y)} L${f(x-sz)} ${f(y)}Z" fill="${c}" stroke="#1b2614" stroke-width=".8"/>`]);
 const forest=(pg,n,fn,c,sz)=>{const xs=pg.map(p=>p[0]),ys=pg.map(p=>p[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);let k=0,g=0;while(k<n&&g<n*30){g++;const x=x0+r()*(x1-x0),y=y0+r()*(y1-y0);if(inP(x,y,pg)){fn(x,y,c,sz*(.8+r()*.4));k++}}};
 forest([[680,70],[780,60],[820,110],[810,200],[790,280],[750,320],[700,320],[672,250],[676,150]],170,pine,"#2f4a28",5.2); /* Mroczna Puszcza */
 forest([[548,332],[588,330],[596,368],[560,378],[540,358]],26,tree,"#d6ab33",5); /* Lothlórien */
 forest([[524,408],[572,404],[584,440],[540,452],[520,432]],30,tree,"#3f5e2c",5); /* Fangorn */
 forest([[244,236],[270,232],[278,250],[252,254]],12,tree,"#4d6a30",4.4); /* Stary Las */
 forest([[150,214],[214,206],[222,252],[160,262]],14,tree,"#7f9a4a",3.4); /* Shire – zagajniki */
 forest([[322,232],[350,234],[344,250],[320,248]],7,tree,"#4d6a30",4); /* Chetwood */
 forest([[738,446],[758,446],[760,594],[738,594],[746,520]],16,tree,"#5f8a3a",4); /* Ithilien */
 forest([[440,560],[480,556],[486,578],[446,582]],8,tree,"#58743a",4); /* lasy Gondoru */
 it.sort((p,q)=>p[0]-q[0]).forEach(x=>s+=x[1]);
 /* budowle */
 const tw=(x,y,h,c)=>s+=`<path d="M${x-4} ${y} L${x-3} ${y-h} L${x} ${y-h-6} L${x+3} ${y-h} L${x+4} ${y}Z" fill="${c}" stroke="#1a1208" stroke-width="1"/>`;
 tw(510,446,22,"#2a2622"); /* Orthank */ s+=`<circle cx="510" cy="446" r="9" fill="none" stroke="#3a3632" stroke-width="1.5" opacity=".7"/>`;
 tw(900,446,26,"#1b1410"); s+=`<circle cx="900" cy="420" r="2.4" fill="#ff7a1a"/>`; /* Barad-dûr */
 s+=`<ellipse cx="836" cy="482" rx="34" ry="22" fill="url(#melava)"/><path d="M816 490 L831 460 L841 460 L856 490Z" fill="#3a2016" stroke="#1a0c06" stroke-width="1.2"/><path d="M833 461 q2 -14 -4 -24 q12 8 8 24z" fill="#ff6a2a" opacity=".85"/><path d="M838 460 q6 -10 2 -20 q8 10 2 20z" fill="#888" opacity=".5"/>`;
 
 s+=`<path d="M655 446 v12" stroke="#cfe6ee" stroke-width="3"/>`; /* Rauros */
 /* nazwy */
 const T=(t,x,y,o={})=>s+=`<text x="${x}" y="${y}" class="mel2${(o.s||13)>=13?" duzy":""}" style="font-size:${o.s||13}px;paint-order:stroke;stroke:${o.k||"#f1e2bf"};stroke-width:${o.k?((o.s||13)>=13?4:2.4):3}px;stroke-opacity:${o.k?.8:.7};${o.c?`fill:${o.c};`:""}${o.o?`opacity:${o.o};`:""}" ${o.r?`transform="rotate(${o.r} ${x} ${y})"`:""}>${t}</text>`;
 T("GÓRY MGLISTE",462,120,{r:-86,s:12});T("MROCZNA PUSZCZA",742,196,{s:13,c:"#f3ead0",o:1,k:"#1e2e18"});T("BIAŁE GÓRY",540,562,{s:11});
 T("ERIADOR",330,130,{s:20,o:.5});T("RHOVANION",860,150,{s:17,o:.5});T("MORDOR",935,500,{s:17,c:"#f3dcc0",o:.9,k:"#2a1610"});
 T("ANDUIN",624,290,{r:-82,s:11,c:"#3f6f86"});T("Brandywina",258,326,{r:-62,s:10,c:"#3f6f86"});T("Isena",352,528,{r:-22,s:10,c:"#3f6f86"});
 T("Fangorn",608,428,{s:10,o:.95});T("Isengard",510,466,{s:10.5,o:.95});T("Wichrowy Czub",366,198,{s:10,o:.9});
 T("Samotna Góra",840,84,{s:10.5,o:.9});T("Morze Rhûn",932,304,{s:10,c:"#3f6f86"});
 
 T("Barad-dûr",900,462,{s:10,c:"#f3dcc0",o:.95,k:"#2a1610"});T("Góra Przeznaczenia",836,508,{s:10,c:"#f3dcc0",o:.95,k:"#2a1610"});
 T("Góry Błękitne",138,330,{r:-86,s:10});T("BELEGAER",190,596,{s:14,c:"#3f6f86"});T("Zatoka Lune",44,214,{s:9,c:"#3f6f86"});s+=`<circle cx="114" cy="206" r="3" fill="#f7f3e8" stroke="#3a4a50" stroke-width="1.2"/>`;T("Szare Przystanie",118,188,{s:9,o:.9});T("Zatoka Belfalas",520,622,{s:11,c:"#3f6f86"});
 
 T("Góry Popielne",880,384,{s:10});T("Góry Cienia",792,568,{r:-88,s:10,c:"#f3dcc0",o:.95,k:"#2a1610"});T("Nurn",905,590,{s:10,c:"#f3dcc0",o:.95,k:"#2a1610"});T("Góry Szare",590,72,{s:10});T("Żelazne Wzgórza",930,108,{s:9.5});T("ENEDWAITH",330,470,{s:14,o:.5});T("Gwathló",300,372,{r:-50,s:9.5,c:"#3f6f86"});
 const town=(x,y,c)=>s+=`<circle cx="${x}" cy="${y}" r="4.2" fill="${c||"#f7f1e2"}" stroke="#3a2a18" stroke-width="1.4"/><circle cx="${x}" cy="${y}" r="1.4" fill="#3a2a18"/>`;
 town(572,504);town(488,500);town(704,518,"#fff");town(728,516,"#cbbfa8");
 T("Edoras",572,492,{s:9.5});T("Helmowy Jar",478,488,{s:9.5});T("Minas Tirith",680,500,{s:9.5});
 T("ROHAN",560,462,{s:16,o:.5});T("GONDOR",650,588,{s:16,o:.5});
 s+=`<path d="M771 408 v-12 l3 -3 l3 3 v12z M783 408 v-12 l3 -3 l3 3 v12z M775 408 h8 v-7 h-8z" fill="#1b1410" stroke="#000" stroke-width=".6"/>`;T("Czarna Brama",752,424,{s:9,o:.95});
 tw(772,530,13,"#4d6e62");T("Minas Morgul",742,548,{s:8.5,o:.95});
 s+=`<ellipse cx="196" cy="130" rx="15" ry="7" fill="url(#mesea)" stroke="#5f7f86" stroke-width="1"/>`;T("Evendim",196,150,{s:9,c:"#3f6f86"});
 /* róża wiatrów */
 s+=`<g transform="translate(84 520)" opacity=".75"><circle r="26" fill="none" stroke="#6a5030" stroke-width="1"/><circle r="20" fill="none" stroke="#6a5030" stroke-width=".6"/><path d="M0 -32 L5 -5 L0 0 L-5 -5Z M0 32 L5 5 L0 0 L-5 5Z M-32 0 L-5 5 L0 0 L-5 -5Z M32 0 L5 5 L0 0 L5 -5Z" fill="#6a5030"/><path d="M0 -32 L5 -5 L0 0Z M0 32 L-5 5 L0 0Z M-32 0 L-5 -5 L0 0Z M32 0 L5 5 L0 0Z" fill="#c9a86a"/><text y="-36" class="mel2" style="font-size:11px;opacity:1">N</text></g>`;
 s+=`<rect x="8" y="8" width="984" height="624" rx="13" fill="none" stroke="#7a5a2e" stroke-width="1.4" opacity=".6"/><rect x="13" y="13" width="974" height="614" rx="10" fill="none" stroke="#7a5a2e" stroke-width=".6" opacity=".5"/>`;
 return MB=s}
