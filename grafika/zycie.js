 /* ===== ŻYCIE W TLE (3.29.0): fajerwerki, ptaki, motyle, latarnia, zębatki, błyski…  Wszystko ma być delikatne i powolne.
    Współrzędne jak w obrazku tła: 1600×900. Źródło: grafika/zycie.js, maski światła i przepływu: grafika/zycie.py ===== */
 const DWA=@@dwa@@;                       // motywy z osobnym tłem „noc-” (bez elementów, które gra rusza sama)
 const NOC={},nazT=t=>RUCH&&!CICHO&&NOC[t]?"noc-"+t:"tlo-"+t;
 const TAU=6.2832,zakl=(a,b,x)=>Math.max(0,Math.min(1,(x-a)/(b-a))),gl3=(a,b,x)=>{x=zakl(a,b,x);return x*x*(3-2*x)};
 /* czy w tym miejscu widać tło (nie zasłania go plansza, panel ani okno) */
 function wolny(x,y){const q=innerWidth/W,e=document.elementFromPoint((x*skala.k+skala.x)*q,(y*skala.k+skala.y)*q);return!!e&&!e.closest("#p3,.bdbg,#stage svg,.fill>*,.tools,#setup,#startrow,#prefs,#hero,.ov,.modal,dialog,#qov,#chp,.logo,button")}
 function miejsce(x0,x1,y0,y1,r=0){let p=null,b=-1;for(let i=0;i<14;i++){const q=[los(x0,x1),los(y0,y1)];let w=wolny(q[0],q[1])?2:0;if(w&&r)for(const[a,c]of[[-r,0],[r,0],[0,r],[0,-r]])if(q[1]+c<2||wolny(q[0]+a,q[1]+c))w++;if(w>b){b=w;p=q}if(b>=(r?6:2))break}return p}
 const gwz={};function gwiazdka(c){if(gwz[c])return gwz[c];const o=document.createElement("canvas");o.width=o.height=96;const g=o.getContext("2d");g.globalCompositeOperation="lighter";const d=g.createRadialGradient(48,48,0,48,48,20);d.addColorStop(0,"#fff");d.addColorStop(.3,c+"88");d.addColorStop(1,c+"00");g.fillStyle=d;g.fillRect(0,0,96,96);
  for(const r of[0,1]){g.save();g.translate(48,48);g.rotate(r*TAU/4);const l=g.createLinearGradient(-46,0,46,0);l.addColorStop(0,c+"00");l.addColorStop(.5,"#ffffff");l.addColorStop(1,c+"00");g.fillStyle=l;g.beginPath();g.moveTo(-46,0);g.quadraticCurveTo(0,-2.6,46,0);g.quadraticCurveTo(0,2.6,-46,0);g.fill();g.restore()}return gwz[c]=o}
 const swiatlo=(c,x,y,rx,ry,a)=>{if(a<=.004)return;X.globalAlpha=Math.min(1,a);X.drawImage(plama(c),x-rx,y-ry,2*rx,2*ry)};
 const BU={bl:0,x:800};                   // „Burza”: siła błysku w tej chwili (0–1) i miejsce uderzenia – korzysta z tego też plansza i deszcz
 const AKTY={
  /* sztuczne ognie: chryzantema, wierzba i pierścień; wznoszą się nad miastem, rozkwitają i gasną */
  fajerwerki(x0,x1,y0,y1,co=[1.5,3.2]){const F=[],K=[["#ffb93a","#fff0c4"],["#ff4f86","#ffe2ec"],["#4fa8ff","#e4f4ff"],["#5cf08c","#eaffe6"],["#a874ff","#f0e6ff"],["#ff8a3c","#fff0d8"],["#5de8e0","#ecffff"]];let n=.4,ost=-1;
   return(s,dt)=>{n-=dt;if(n<0&&F.length<4){n=los(co[0],co[1]);const[x,y]=miejsce(x0,x1,y0,y1,52);let k;do{k=Math.random()*K.length|0}while(k==ost);ost=k;const r=Math.random(),typ=r<.62?0:r<.84?1:2,R=los(46,document.body.classList.contains("ingame")?74:96)*(typ==1?.9:1),N=typ==2?34:58+R*.3|0,I=[];
     for(let i=0;i<N;i++){const a=i*2.39996+los(-.1,.1),z=typ==2?1:Math.sqrt(1-Math.pow(1-2*(i+.5)/N,2)),q=typ==2?1:los(.84,1.05);I.push([Math.cos(a)*z*q,(typ==2?Math.sin(a)*.42:Math.sin(a)*z)*q,los(0,TAU)])}
     F.push({x,y,R,typ,I,c:typ==1?["#ffc65a","#fff2cc"]:K[k],t:-los(.9,1.25),x1:x+los(-26,26)})}
    X.globalCompositeOperation="lighter";X.lineCap="round";
    for(let i=F.length;i--;){const f=F[i];f.t+=dt;const t=f.t;if(t<0){const u=t+1.1,h=Math.max(0,-t),g=h*h*190,yy=f.y+g,xx=f.x+(f.x1-f.x)*h;if(yy<345){const L=X.createLinearGradient(xx,yy,xx+(f.x1-f.x)*.12,yy+34+h*50);L.addColorStop(0,"rgba(255,232,180,.75)");L.addColorStop(1,"rgba(255,190,110,0)");X.globalAlpha=.8;X.strokeStyle=L;X.lineWidth=1.7;X.beginPath();X.moveTo(xx,yy);X.lineTo(xx+(f.x1-f.x)*.12,yy+34+h*50);X.stroke();swiatlo("#ffe6b0",xx,yy,6,6,.8)}continue}
     const zy=f.typ==1?3.4:2.7;if(t>zy){F.splice(i,1);continue}const ga=t<.12?t/.12:1-gl3(zy*.42,zy,t),e=u=>1-Math.exp(-Math.max(0,u)*(f.typ==1?1.7:2.3)),G=f.typ==1?21:11,b=Math.max(0,t-(f.typ==1?.62:.3)),e0=e(b),e1=e(t),y0=G*b*b,y1=G*t*t;
     swiatlo(f.c[0],f.x,f.y+y1*.5,f.R*2.5,f.R*2.1,.34*ga*Math.exp(-t*.55));if(t<.35)swiatlo("#ffffff",f.x,f.y,f.R*.5*(1-t),f.R*.5*(1-t),(1-t/.35)*.9);
     X.beginPath();for(const p of f.I){X.moveTo(f.x+p[0]*f.R*e0,f.y+p[1]*f.R*e0+y0);X.lineTo(f.x+p[0]*f.R*e1,f.y+p[1]*f.R*e1+y1)}
     X.strokeStyle=f.c[0];X.globalAlpha=.20*ga;X.lineWidth=5;X.stroke();X.globalAlpha=.74*ga;X.lineWidth=1.5;X.stroke();
     X.globalAlpha=.95*ga;X.fillStyle=f.c[1];X.beginPath();for(const p of f.I){if(t>1&&Math.sin(s*13+p[2]*9)<-.1)continue;const x=f.x+p[0]*f.R*e1,y=f.y+p[1]*f.R*e1+y1,r=1.55*(1-.35*t/zy);X.moveTo(x+r,y);X.arc(x,y,r,0,7)}X.fill()}
    X.globalCompositeOperation="source-over"}},
  /* ptaki w oddali: przelatują co jakiś czas; g=1 szybują (orły, bociany) */
  ptaki(o){const{n=5,y=[40,150],r=[5,8],kol="#2a3040",v=30,co=[14,34],g=0,a=.75}=o;let S=null,cz=los(2,7);
   return(s,dt)=>{if(!S){cz-=dt;if(cz>0)return;const L=Math.random()<.5?1:-1,yy=los(y[0],y[1]);S={x:L>0?-90:1690,y:yy,L,vy:los(-3,1.2),B:Array.from({length:Math.max(1,Math.round(n*los(.6,1.15)))},(_,i)=>({x:-L*(i%2?i:i+1)*los(10,17)*(r[1]/7),y:(i%2?1:-1)*i*los(3,6.5)*(r[1]/7),r:los(r[0],r[1]),f:los(0,TAU),w:los(.88,1.14)}))}}
    S.x+=S.L*v*dt;S.y+=S.vy*dt;X.strokeStyle=X.fillStyle=kol;X.lineCap="round";X.lineJoin="round";X.globalAlpha=a;
    for(const b of S.B){const x=S.x+b.x+Math.sin(s*.3+b.f)*4,y=S.y+b.y+Math.sin(s*.45*b.w+b.f)*3.5,szyb=g?gl3(.35,.8,Math.sin(s*.33*b.w+b.f*2)):1,w=g?.34+szyb*.55*Math.sin(s*5*b.w+b.f):.22+.72*Math.sin(s*(7.4-b.r*.28)*b.w+b.f),R=b.r;X.lineWidth=Math.max(.9,R*.17);
     X.beginPath();X.moveTo(x-R*1.5,y-R*.62*w);X.quadraticCurveTo(x-R*.72,y-R*(.52*w+.24),x,y);X.quadraticCurveTo(x+R*.72,y-R*(.52*w+.24),x+R*1.5,y-R*.62*w);X.stroke();X.beginPath();X.ellipse(x+S.L*R*.12,y+R*.05,R*.38,R*.13,0,0,7);X.fill()}
    if(S.x<-220||S.x>1820){S=null;cz=los(co[0],co[1])}}},
  /* nietoperze: krążą i trzepoczą */
  nietoperze(n,y,r,kol="#1a0f22"){const B=Array.from({length:n},(_,i)=>({f:los(0,TAU),g:los(0,TAU),v:los(.05,.09)*(i%2?1:-1),r:los(r[0],r[1]),x:los(150,1450),y:los(y[0],y[1])}));
   return s=>{X.fillStyle=kol;X.globalAlpha=.9;for(const b of B){const x=b.x+Math.sin(s*b.v*2.1+b.f)*330+Math.sin(s*.5+b.g)*26,y=b.y+Math.sin(s*b.v*3.3+b.g)*46+Math.sin(s*1.1+b.f)*9,w=Math.sin(s*8.5+b.f),R=b.r;X.save();X.translate(x,y);X.rotate(Math.sin(s*.4+b.f)*.22);X.beginPath();X.moveTo(0,-R*.18);X.lineTo(-R*.10,-R*.36);X.lineTo(-R*.16,-R*.10);
     for(const q of[-1,1]){const T=-R*(.10+.5*w);if(q<0){X.quadraticCurveTo(-R*.62,-R*.30+T*.5,-R*1.35,T);X.quadraticCurveTo(-R*1.02,T*.55+R*.10,-R*.88,T*.4+R*.30);X.quadraticCurveTo(-R*.66,T*.2+R*.12,-R*.45,R*.32);X.quadraticCurveTo(-R*.25,R*.16,0,R*.42)}else{X.quadraticCurveTo(R*.25,R*.16,R*.45,R*.32);X.quadraticCurveTo(R*.66,T*.2+R*.12,R*.88,T*.4+R*.30);X.quadraticCurveTo(R*1.02,T*.55+R*.10,R*1.35,T);X.quadraticCurveTo(R*.62,-R*.30+T*.5,R*.16,-R*.10)}}
     X.lineTo(R*.10,-R*.36);X.closePath();X.fill();X.restore()}}},
  /* motyle: przelatują z miejsca na miejsce i przysiadają */
  motyle(n,x,y,K){const M=[];
   return(s,dt)=>{while(M.length<n){const[a,b]=miejsce(x[0],x[1],y[0],y[1]);M.push({x:a,y:b,cx:a,cy:b,f:los(0,TAU),c:K[M.length%K.length],cz:los(2,9),r:los(6.5,9.5),k:0})}
    for(const m of M){m.cz-=dt;if(m.cz<0){m.cz=los(9,20);[m.cx,m.cy]=miejsce(x[0],x[1],y[0],y[1])}const dx=m.cx-m.x,dy=m.cy-m.y,d=Math.hypot(dx,dy),v=Math.min(34,d*.55);if(d>1){m.x+=dx/d*v*dt;m.y+=dy/d*v*dt}const lot=gl3(6,40,d);m.k+=((dx>0?.35:-.35)*lot-m.k)*dt*1.5;
     const px=m.x+Math.sin(s*.9+m.f)*9*lot,py=m.y+(Math.sin(s*1.7+m.f)*8+Math.sin(s*3.1+m.f*2)*3)*lot,skr=lot>.2?.28+.72*Math.abs(Math.cos(s*5.4+m.f)):.5+.5*Math.abs(Math.cos(s*.8+m.f)),R=m.r;
     X.save();X.translate(px,py);X.rotate(m.k);X.globalAlpha=.94;for(const q of[-1,1]){X.save();X.scale(q*skr,1);X.fillStyle=m.c[0];X.beginPath();X.ellipse(R*.62,-R*.34,R*.66,R*.50,-.62,0,7);X.fill();X.fillStyle=m.c[1];X.beginPath();X.ellipse(R*.46,R*.42,R*.42,R*.36,.6,0,7);X.fill();X.fillStyle="rgba(255,255,255,.55)";X.beginPath();X.arc(R*.82,-R*.48,R*.13,0,7);X.fill();X.restore()}
     X.fillStyle="#2a1c14";X.beginPath();X.ellipse(0,0,R*.10,R*.52,0,0,7);X.fill();X.restore()}}},
  /* latarnia morska: obracający się snop światła */
  latarnia(x,y,L=1150){return s=>{const A=s*.42;X.globalCompositeOperation="lighter";for(const o of[0,Math.PI]){const c=Math.cos(A+o),z=Math.sin(A+o),ex=x+c*L,ey=y+z*95+10,w=26+46*(1+z)*(.4+.6*Math.abs(c)),a=.05+.23*Math.abs(c);const g=X.createLinearGradient(x,y,ex,ey);g.addColorStop(0,`rgba(255,244,214,${a})`);g.addColorStop(.45,`rgba(255,240,205,${a*.42})`);g.addColorStop(1,"rgba(255,240,205,0)");X.fillStyle=g;X.globalAlpha=1;const nx=-(ey-y),ny=ex-x,d=Math.hypot(nx,ny)||1;for(const q of[1,.55]){X.beginPath();X.moveTo(x+nx/d*5*q,y+ny/d*5*q);X.lineTo(ex+nx/d*w*q,ey+ny/d*w*q);X.lineTo(ex-nx/d*w*q,ey-ny/d*w*q);X.lineTo(x-nx/d*5*q,y-ny/d*5*q);X.fill()}if(z>0)swiatlo("#fff2cc",x,y,90+120*Math.pow(z,6),70+80*Math.pow(z,6),.10+.42*Math.pow(z,6))}X.globalCompositeOperation="source-over"}},
  /* kołyszące się reflektory: [x,y,kąt,wychylenie,długość,szerokość,kolor,moc] */
  reflektory(...L){return s=>{X.globalCompositeOperation="lighter";L.forEach(([x,y,k,d,l,w,c,m=.16],i)=>{const a=k+d*Math.sin(s*.31+i*1.9),ex=x+Math.sin(a)*l,ey=y+Math.cos(a)*l,g=X.createLinearGradient(x,y,ex,ey),mo=m*(.8+.2*Math.sin(s*.5+i));g.addColorStop(0,c+"ff");g.addColorStop(.5,c+"66");g.addColorStop(1,c+"00");X.fillStyle=g;for(const q of[1,.6]){X.globalAlpha=mo*.6;X.beginPath();X.moveTo(x-3,y);X.lineTo(ex-Math.cos(a)*w*q,ey+Math.sin(a)*w*q);X.lineTo(ex+Math.cos(a)*w*q,ey-Math.sin(a)*w*q);X.lineTo(x+3,y);X.fill()}});X.globalCompositeOperation="source-over"}},
  /* zajączki z kuli lustrzanej */
  dysko(n,y0,y1,K){return s=>{X.globalCompositeOperation="lighter";for(let i=0;i<n;i++){const u=(i*.61803+s*.0105)%1,q=(i*.7548)%1,x=-60+1720*u,y=y0+(y1-y0)*q+Math.sin(u*TAU+i)*16,r=8+9*((i*.37)%1);swiatlo(K[i%K.length],x,y,r*1.5,r,.34*Math.sin(Math.PI*u)*(.6+.4*Math.sin(s*.8+i)))}X.globalCompositeOperation="source-over"}},
  /* pojedyncze błyski na podanych punktach [x,y] albo w prostokątach [x0,y0,x1,y1] */
  blask(P,c="#ffffff",co=[.8,2.6],r=17){const B=[];let n=.5;return(s,dt)=>{n-=dt;if(n<0){n=los(co[0],co[1]);const p=wyb(P);B.push({x:p.length>2?los(p[0],p[2]):p[0],y:p.length>2?los(p[1],p[3]):p[1],t:0,r:r*los(.6,1.1),k:los(-.25,.25)})}X.globalCompositeOperation="lighter";for(let i=B.length;i--;){const b=B[i];b.t+=dt/1.35;if(b.t>1){B.splice(i,1);continue}const q=Math.sin(Math.PI*b.t),R=b.r*(.45+.55*q);X.save();X.translate(b.x,b.y);X.rotate(b.k+b.t*.35);X.globalAlpha=q*.92;X.drawImage(gwiazdka(c),-R,-R,2*R,2*R);X.restore()}X.globalCompositeOperation="source-over"}},
  /* bąbelki: [x,y dołu,y góry,szerokość,liczba,kolor,promień] */
  bable(...L){return s=>{L.forEach(([x,y0,y1,w,n,c,r=1.6],j)=>{X.fillStyle=c;for(let i=0;i<n;i++){const u=(s*(.16+.05*((i*.37)%1))+i*.618)%1;X.globalAlpha=.75*Math.sin(Math.PI*Math.min(1,u*1.05));X.beginPath();X.arc(x+(((i*.713+j*.3)%1)-.5)*w+Math.sin(s*1.4+i*2)*1.2,y0+(y1-y0)*u,r*(.6+.6*((i*.51)%1))*(.6+.5*u),0,7);X.fill()}})}},
  /* światła pojazdów na torach: [x0,y0,x1,y1,czas,wielkość,kolor] */
  pojazdy(...L){return s=>{X.globalCompositeOperation="lighter";L.forEach(([x0,y0,x1,y1,T,r,c],i)=>{const u=((s/T)+i*.37)%1.25;if(u>1)return;const x=x0+(x1-x0)*u,y=y0+(y1-y0)*u+Math.sin(s*.5+i)*2,a=gl3(0,.08,u)*(1-gl3(.92,1,u)),d=Math.hypot(x1-x0,y1-y0),ux=(x1-x0)/d,uy=(y1-y0)/d,g=X.createLinearGradient(x-ux*r*9,y-uy*r*9,x,y);g.addColorStop(0,c+"00");g.addColorStop(1,c+"cc");X.globalAlpha=a*.6;X.strokeStyle=g;X.lineWidth=r*.7;X.lineCap="round";X.beginPath();X.moveTo(x-ux*r*9,y-uy*r*9);X.lineTo(x,y);X.stroke();swiatlo(c,x,y,r*2.6,r*2.6,a*.95);swiatlo("#ffffff",x,y,r,r,a)});X.globalCompositeOperation="source-over"}},
  /* mrugające lampki kontrolne: [x,y,promień,kolor,okres] */
  lampki(...L){return s=>{X.globalCompositeOperation="lighter";L.forEach(([x,y,r,c,T],i)=>swiatlo(c,x,y,r,r,.9*Math.pow(Math.max(0,Math.sin(s*TAU/T+i*1.7)),3)));X.globalCompositeOperation="source-over"}},
  /* satelita sunący po niebie */
  satelita(y=[20,130],co=[16,38]){let S=null,n=los(3,9);return(s,dt)=>{if(!S){n-=dt;if(n>0)return;const L=Math.random()<.5?1:-1;S={x:L>0?-10:1610,y:los(y[0],y[1]),L,v:los(20,32),vy:los(-2,3)}}S.x+=S.L*S.v*dt;S.y+=S.vy*dt;X.globalAlpha=.9;X.fillStyle="#eef4ff";X.beginPath();X.arc(S.x,S.y,1.5,0,7);X.fill();X.globalCompositeOperation="lighter";swiatlo("#ff6a5a",S.x,S.y,9,9,.8*Math.pow(Math.max(0,Math.sin(s*2.6)),6));X.globalCompositeOperation="source-over";if(S.x<-20||S.x>1620){S=null;n=los(co[0],co[1])}}},
  /* żaglówki na horyzoncie: [x,y,wielkość,prędkość] */
  zaglowki(...L){return s=>{for(const[x0,y,r,v]of L){const x=((x0+s*v)%1760+1760)%1760-80,k=v>0?1:-1;X.save();X.translate(x,y+Math.sin(s*.7+x0)*.8);X.rotate(Math.sin(s*.55+x0)*.035);X.scale(k,1);X.globalAlpha=.92;X.fillStyle="#fdfdfb";X.beginPath();X.moveTo(0,-r*2.5);X.quadraticCurveTo(r*1.25,-r*1.1,r*1.15,-r*.18);X.lineTo(.06*r,-r*.18);X.closePath();X.fill();X.fillStyle="#e8a33a";X.beginPath();X.moveTo(-.12*r,-r*2.2);X.quadraticCurveTo(-r*.7,-r*.9,-r*.82,-r*.2);X.lineTo(-.12*r,-r*.2);X.closePath();X.fill();X.fillStyle="#7a4a34";X.beginPath();X.moveTo(-r*1.05,-r*.12);X.lineTo(r*1.3,-r*.12);X.lineTo(r*.9,r*.24);X.lineTo(-r*.75,r*.24);X.closePath();X.fill();X.globalAlpha=.25;X.fillStyle="#fff";X.fillRect(-r*1.3,r*.27,r*2.9,1);X.restore()}}},
  /* kręgi po kroplach deszczu na mokrej ziemi */
  kregi(n,y0,y1,c="#dfe8f6"){const K=[];return(s,dt)=>{while(K.length<n){const[x,y]=miejsce(0,1600,y0,y1);K.push({x,y,t:los(-1.6,0)})}X.strokeStyle=c;for(const k of K){k.t+=dt*1.15;if(k.t>1){const[x,y]=miejsce(0,1600,y0,y1);k.x=x;k.y=y;k.t=los(-1.2,0);continue}if(k.t<0)continue;const g=.45+.75*(k.y-y0)/(y1-y0),r=(2+15*k.t)*g;X.globalAlpha=.42*(1-k.t);X.lineWidth=1.1;X.beginPath();X.ellipse(k.x,k.y,r,r*.4,0,0,7);X.stroke()}}},
  /* snujące się pasma mgły: [y,wysokość,krycie,prędkość] */
  mgla(c,...L){return s=>{L.forEach(([y,h,a,v],j)=>{for(let i=0;i<4;i++){const x=((i*560+j*230+s*v)%2240+2240)%2240-320,q=.75+.25*Math.sin(s*.09+i*2+j);swiatlo(c,x,y+Math.sin(s*.07+i+j)*8,390,h,a*q)}})}},
  /* snop ciepłego światła lampy, która lekko się kołysze */
  lampa(x,y,rx,ry,c,a=.10,d=34){return s=>{X.globalCompositeOperation="lighter";swiatlo(c,x+Math.sin(s*.5)*d,y+Math.cos(s*1)*d*.12,rx,ry,a*(1+.12*Math.sin(s*.83)));X.globalCompositeOperation="source-over"}},
  /* przybój: jasna, cienka piana wchodzi na piasek i cofa się */
  przyboj(y){return s=>{const p=.5+.5*Math.sin(s*.42);for(const[o,a,w]of[[0,.55,3.4],[5,.22,7]]){X.globalAlpha=a*(.55+.45*p);X.strokeStyle="#ffffff";X.lineWidth=w;X.lineCap="round";X.beginPath();for(let x=-20;x<=1620;x+=20){const yy=y+p*13-o+Math.sin(x*.011+1)*3.2+Math.sin(x*.027+s*.16)*2.2;x<0?X.moveTo(x,yy):X.lineTo(x,yy)}X.stroke()}}},
  /* sanie Mikołaja na tle nieba */
  sanie(y){let S=null,n=los(6,14);const ren=(x,b)=>{X.save();X.translate(x,b);X.beginPath();X.ellipse(0,0,7.4,3.1,-.08,0,7);X.fill();X.beginPath();X.moveTo(5,-1.5);X.quadraticCurveTo(8,-4,8.6,-7.6);X.lineTo(12.4,-6.6);X.quadraticCurveTo(12.8,-5,10,-4.6);X.quadraticCurveTo(9,-1,6,2);X.closePath();X.fill();X.lineWidth=.9;X.beginPath();X.moveTo(9,-7.5);X.quadraticCurveTo(7.4,-10.5,8.2,-13);X.moveTo(8.3,-10);X.lineTo(5.9,-12.2);X.moveTo(9.4,-7.7);X.quadraticCurveTo(10,-10.4,12,-12);X.stroke();return()=>X.restore()};
   return(s,dt)=>{if(!S){n-=dt;if(n>0)return;S={x:-260,y:los(y[0],y[1])}}S.x+=46*dt;const yy=x=>S.y+Math.sin(x*.006+s*.5)*9-Math.sin(Math.PI*zakl(-100,1700,x))*26;X.fillStyle=X.strokeStyle="#0b1230";X.lineCap="round";X.globalAlpha=.95;const Rn=[];swiatlo("#7f9ae0",S.x+70,yy(S.x+70)-4,150,34,.22);X.globalAlpha=.95;
    for(let i=0;i<4;i++){const x=S.x+66+i*27,b=yy(x),k=ren(x,b),f=s*6.4+i*1.3;X.lineWidth=1.25;X.beginPath();for(const[u,q]of[[-5.4,0],[-4.2,2.4],[3.8,1.1],[5,3.4]]){const a=Math.sin(f+q)*3.4;X.moveTo(u,2);X.lineTo(u+a*.5,5.6);X.lineTo(u+a,9.2)}X.stroke();k();Rn.push([x,b])}
    const sy=yy(S.x);X.lineWidth=.8;X.beginPath();X.moveTo(S.x+16,sy-2);for(const[x,b]of Rn)X.lineTo(x,b-2.6);X.stroke();
    X.save();X.translate(S.x,sy);X.beginPath();X.moveTo(-19,-10);X.quadraticCurveTo(-15,4,-5,4);X.lineTo(11,4);X.quadraticCurveTo(18,3,17,-5);X.quadraticCurveTo(13,-1,7,-1.4);X.quadraticCurveTo(-3,-1,-6,-7);X.quadraticCurveTo(-12,-9,-19,-10);X.fill();X.lineWidth=1.3;X.beginPath();X.moveTo(-17,8.4);X.lineTo(15,8.4);X.quadraticCurveTo(21,8,20,3);X.moveTo(-8,4);X.lineTo(-9,8);X.moveTo(8,4);X.lineTo(8,8);X.stroke();X.beginPath();X.ellipse(-11,-13,7.2,8,0,0,7);X.fill();X.beginPath();X.ellipse(2,-7,4.4,6,0,0,7);X.fill();X.beginPath();X.arc(2.6,-14.4,2.9,0,7);X.fill();X.beginPath();X.moveTo(0,-16);X.lineTo(5.4,-16);X.quadraticCurveTo(2,-21,-3.4,-19);X.closePath();X.fill();X.restore();
    X.globalCompositeOperation="lighter";for(let i=0;i<16;i++){const u=(s*.32+i*.0625)%1;swiatlo("#ffe6a0",S.x-22-u*120,yy(S.x-22-u*120)+4+((i*37)%13)-6+u*14,3.4,3.4,(1-u)*.85*(.5+.5*Math.sin(s*7+i*2)))}X.globalCompositeOperation="source-over";if(S.x>1800){S=null;n=los(26,52)}}},
  /* mały wir pyłu wędrujący po Marsie */
  wir(x0,x1,y,h){return s=>{const u=.5+.5*Math.sin(s*.035),x=x0+(x1-x0)*u;for(let i=0;i<16;i++){const q=i/15,r=(5+19*q*q)*h/90,xx=x+Math.sin(s*1.5+q*4)*5*q+q*q*10;swiatlo("#e8a274",xx+Math.sin(s*3.4-q*9)*r*.5,y-h*q,r*1.5,h*.075,.30*(1-q*.75))}}},
  /* krople fontanny: [x,y środka,promień,wysokość] */
  /* duża fontanna (Grabów): krople lecą po łukach z obrzeża do środka i w górę w pióropuszu; x,y = środek lustra, rx,ry = basen, h = wysokość łuku, px,py,ph = pióropusz */
  basen(x,y,rx,ry,h,px,py,ph){return s=>{X.fillStyle="#ffffff";for(let i=0;i<88;i++){const u=(s*.34+i*.6180)%1,a=Math.PI*2*((i%44)+.5)/44,d=1-.70*u,xx=x+Math.cos(a)*rx*d,yy=y+Math.sin(a)*ry*d-h*4*u*(1-u)*(1-.18*u);X.globalAlpha=.55*Math.min(1,u*6)*(1-u*.35);X.beginPath();X.arc(xx,yy,1.35,0,7);X.fill()}
   for(let i=0;i<40;i++){const u=(s*.42+i*.6180)%1,k=((i*.37)%1-.5)*2,z=.62+.38*((i*.53)%1);X.globalAlpha=.6*(1-u*.6);X.beginPath();X.arc(px+k*26*u,py-ph*z*4*u*(1-u),1.4,0,7);X.fill()}}},
  fontanna(x,y,r,h){return s=>{X.fillStyle="#ffffff";for(let i=0;i<64;i++){const u=(s*.62+i*.6180)%1,a=i*2.39996,d=r*(.35+.65*((i*.37)%1)),xx=x+Math.cos(a)*d*u,yy=y-h*4*u*(1-u)*(.62+.38*((i*.53)%1))+Math.sin(a)*d*.22*u;X.globalAlpha=.62*(1-u*.55);X.beginPath();X.arc(xx,yy,1.25,0,7);X.fill()}}},
  /* śnieg padający za szybą: O = wielokąty szyb, trzy plany (dalekie drobne i wolne, bliskie większe i trochę rozmyte) */
  snieg_w_oknie(O,n=96){const x0=Math.min(...O.flat().map(p=>p[0]))-14,x1=Math.max(...O.flat().map(p=>p[0]))+14,y1=Math.max(...O.flat().map(p=>p[1]))+6,D=new Path2D;for(const o of O){o.forEach(([x,y],i)=>i?D.lineTo(x,y):D.moveTo(x,y));D.closePath()}
   const F=Array.from({length:n},(_,i)=>{const z=i<n*.5?0:i<n*.85?1:2;return{z,x:los(x0,x1),y:los(-12,y1),r:[los(.55,.9),los(.95,1.5),los(1.7,2.5)][z],v:[los(7,11),los(12,18),los(20,29)][z],f:los(0,TAU),g:los(.5,1.1)}});
   return(s,dt)=>{X.save();X.clip(D);const w=5+5*Math.sin(s*.17)+3*Math.sin(s*.43+1);for(const z of[0,1,2]){X.fillStyle="#ffffff";X.globalAlpha=[.62,.9,.85][z];if(z<2)X.beginPath();for(const p of F){if(p.z!=z)continue;p.y+=p.v*dt;p.x+=(w*[.35,.7,1.1][z]+Math.sin(s*p.g+p.f)*[2.5,4.5,7][z])*dt;if(p.y>y1+4){p.y=-los(6,14);p.x=los(x0,x1)}if(p.x>x1)p.x-=x1-x0;if(z<2){X.moveTo(p.x+p.r,p.y);X.arc(p.x,p.y,p.r,0,7)}else swiatlo("#ffffff",p.x,p.y,p.r*2.1,p.r*2.1,.95)}if(z<2)X.fill()}X.restore()}},
  /* ulewa: ukośne smugi w trzech planach (każdy plan jednym pociągnięciem) i gęsta, drobna zasłona w oddali; wiatr zmienia pochylenie */
  ulewa(n=[430,270,96]){const ml=window.LEKKO?.45:1,L=[[n[0],760,18,.95,.30],[n[1],1120,35,1.3,.33],[n[2],1650,68,2,.25]].map(([k,v,l,w,a])=>({v,l,w,a,k:Math.round(k*ml),P:[]}));const T=document.createElement("canvas");T.width=T.height=384;{const g=T.getContext("2d");g.strokeStyle="#d4e2f4";g.lineWidth=1;for(let i=0;i<300;i++){const x=los(0,384),y=los(0,384),l=los(9,22);g.globalAlpha=los(.10,.34);for(const a of[-384,0,384])for(const b of[-384,0,384]){g.beginPath();g.moveTo(x+a,y+b);g.lineTo(x+a-l*.2,y+b+l);g.stroke()}}}
   let k=.2;return(s,dt)=>{const x0=-skala.x/skala.k,x1=x0+W/skala.k,sz=x1-x0,g=.84+.16*Math.sin(s*.31)*Math.sin(s*.13+2);k+=((.20+.07*Math.sin(s*.21)+.05*Math.sin(s*.57+1))-k)*Math.min(1,dt*2);
    for(const[m,v,a]of[[1,560,.52],[1.6,820,.46]]){const w=384*m,q=(s*v)%w,p=(-s*v*.2)%w;X.globalAlpha=a*g;for(let y=q-w;y<900;y+=w)for(let x=x0+p-((x0%w)+w)%w-w;x<x1+w;x+=w)if(x+w>x0)X.drawImage(T,x,y,w+.5,w+.5)}
    X.strokeStyle="#dbe7f7";X.lineCap="round";for(const l of L){const N=Math.round(l.k*Math.min(1.15,.35+sz/2000));while(l.P.length<N)l.P.push([los(0,1),los(-80,940),los(.75,1.25)]);X.lineWidth=l.w;X.globalAlpha=Math.min(1,l.a*g+.10*BU.bl);X.beginPath();for(let i=0;i<N;i++){const p=l.P[i];p[1]+=l.v*p[2]*dt;if(p[1]>940){p[1]=-los(10,90);p[0]=los(0,1)}const y=p[1],x=x0+p[0]*(sz+190)-y*k,h=l.l*p[2];X.moveTo(x,y);X.lineTo(x+h*k,y-h)}X.stroke()}}},
  /* pioruny: o.obr – ta sama scena oświetlona błyskawicą z lewej i z prawej, o.hor – horyzont, o.przed – kształty stojące przed piorunem.
     Trzy rodzaje: 0 blisko (gruby, głośny grzmot zaraz po błysku), 1 dalej (cieńszy, grzmot po 1,5–3 s), 2 sam rozbłysk w chmurach i daleki pomruk.
     Najwyżej dwa błyski w jednym uderzeniu i co najmniej kilka sekund przerwy: szybkie migotanie bywa groźne dla osób z padaczką światłoczułą. */
  pioruny(o){const im=[];o.obr.forEach((n,i)=>obrazek(n).then(q=>im[i]=q).catch(()=>{}));const za=new Path2D;za.rect(-60,-60,1720,1020);for(const p of o.przed){p.forEach(([x,y],i)=>i?za.lineTo(x,y):za.moveTo(x,y));za.closePath()}
   let n=los(2.4,3.6),B=null,ile=0;BU.bl=0;
   const lam=(a,b,d,k)=>{let P=[a,b];for(let i=0;i<k;i++){const N=[P[0]];for(let j=1;j<P.length;j++){const[u,v]=P[j-1],[x,y]=P[j],t=los(.4,.6),e=(Math.random()+Math.random()+Math.random()-1.5)*1.25*d;N.push([u+(x-u)*t-(y-v)*e,v+(y-v)*t+(x-u)*e],P[j])}P=N}return P};
   const gdzie=()=>{let b=-1,X0=300;for(let i=0;i<34;i++){const x=los(40,1560);if(x>o.lat[0]&&x<o.lat[1])continue;let w=Math.random()*.9;for(let y=70;y<330;y+=42)for(const u of[-42,0,42])if(wolny(x+u,y))w+=u?.3:.5;if(w>b){b=w;X0=x}}return X0};
   const nowy=()=>{const r=Math.random(),py=document.getElementById("qov"),typ=!ile?0:py?(r<.4?1:2):r<.40?0:r<.72?1:2,x=gdzie(),G=[],D=[];ile++;if(typ<2){const y0=typ?los(120,175):los(34,64),x1=x+los(-46,46),M=lam([x,y0],[x1,o.hor+(typ?-1:los(0,5))],.30,typ?6:7);D.push([M,typ?1.35:2.5,typ?1:1.7]);const m=typ?4:9;for(let i=0;i<m;i++){const j=(los(.08,.76)*M.length)|0,p=M[j],z=Math.random()<.5?-1:1,L=los(36,120)*(typ?.6:1),a=los(.35,1.05),g=lam(p,[p[0]+z*Math.sin(a)*L,p[1]+Math.cos(a)*L],.28,5);D.push([g,typ?.8:1.25,.35,j/M.length]);if(Math.random()<.55){const q=g[g.length>>1];D.push([lam(q,[q[0]+z*los(8,38),q[1]+los(14,44)],.28,4),.7,.3,j/M.length+.05])}}}
     const op=[los(.35,.9),los(1.5,3),los(2.4,4.6)][typ];try{window.DZW&&DZW.grzmot(x/1600,typ,op)}catch(e){}return{t:0,typ,x,D,dr:los(.13,.20),m2:los(.55,.85),dwa:Math.random()<.7,moc:[1,.62,.55][typ],str:x<800?0:1}};
   return(s,dt)=>{n-=dt;if(n<0&&!B){B=nowy();n=document.getElementById("qov")?los(11,20):los(6.5,14)}if(!B){BU.bl=0;return}B.t+=dt;const t=B.t,p=u=>u<0?0:Math.min(1,u/.035)*(.62*Math.exp(-u/.085)+.38*Math.exp(-u/.42));let f=B.typ==2?.75*Math.sin(Math.min(1,t/.9)*Math.PI)*(.75+.25*Math.sin(t*9+B.x)):Math.max(p(t),B.dwa?B.m2*p(t-B.dr):0);f*=B.moc;BU.bl=f;BU.x=B.x;if(t>(B.typ==2?.92:1.7)||(t>.4&&f<.012)){B=null;BU.bl=0;return}
     const q=im[B.str];if(q){X.globalAlpha=Math.min(.94,f*1.05);X.drawImage(q,0,0,1600,900)}
     X.save();X.clip(za,"evenodd");X.globalCompositeOperation="lighter";swiatlo("#c9d6ff",B.x,B.typ==2?150:120,B.typ==2?330:300,B.typ==2?120:190,f*(B.typ==2?.38:.42));
     if(B.D.length){const od=Math.min(1,t/.05+.25),g=Math.min(1,f*1.7/B.moc);X.lineCap=X.lineJoin="round";for(const[w,a,c]of[[9,.10,"#7f9dff"],[4.2,.24,"#a9c0ff"],[1.7,.75,"#dce6ff"],[1,1,"#ffffff"]]){X.strokeStyle=c;for(const[P,m,z,od0=0]of B.D){if(od<od0)continue;const N=P.length,K=Math.ceil(N*(od0?1:od)),C=6;for(let i=0;i<C;i++){const a0=(i*N/C)|0,a1=Math.min(K,((i+1)*N/C|0)+1);if(a1-a0<2)break;X.globalAlpha=a*g*Math.min(1,m*.8)*(od0||i?1:.6);X.lineWidth=w*(m+(z-m)*i/C)*.62;X.beginPath();for(let j=a0;j<a1;j++)j>a0?X.lineTo(P[j][0],P[j][1]):X.moveTo(P[j][0],P[j][1]);X.stroke()}}}}
     X.restore()}},
  /* „Nocny pociąg”: las przesuwa się za oknami. Pasy z arkusza kraj-pociag (daleki grzbiet, ściana lasu, polana z leśniczówką, skarpa) i pojedyncze drzewa przy torach jadą z różną prędkością;
     okno-pociag: RGB = odbicie wnętrza w szybie, A = kształt szyb (przycina las do okien). P – układ arkusza, U – prędkości i wysokości pasów (grafika/pociag/warstwy.json) */
  pociag(P,U){let K=null,O=null;obrazek("kraj-pociag").then(i=>K=i).catch(()=>{});obrazek("okno-pociag").then(i=>O=i).catch(()=>{});const c=document.createElement("canvas"),g=c.getContext("2d"),HG=440,D=[],S=[],M=U.pasy.map(p=>{const[k,y,h,a]=p[3],m=g.createLinearGradient(0,y-2*h,0,y+2*h);for(let i=0;i<=12;i++){const u=i/6-1;m.addColorStop(i/12,k+Math.round(255*a*Math.exp(-u*u*4)).toString(16).padStart(2,"0"))}return[m,y-2*h,4*h]});
   let r=0,dr=los(0,4000),nd=-150,ost=-1,lat=null,nl=los(9,18),slup=los(200,900);
   const kaw=(n,x,y)=>{const[a,b,w,h]=P[n];g.drawImage(K,a,b,w,h,x,y,w,h)};
   return(s,dt)=>{if(!K||!O)return;const q=Math.min(1.25,Math.max(.5,skala.k));if(Math.abs(q-r)>.01){r=q;c.width=Math.round(1600*r);c.height=Math.round(HG*r)}
    dr+=dt;const T=dr,bu=.8*Math.sin(s*4.6)+.5*Math.sin(s*7.9+1);g.setTransform(r,0,0,r,0,0);g.globalAlpha=1;g.globalCompositeOperation="source-over";kaw("niebo",0,0);
    U.pasy.forEach(([n,v,y],i)=>{const w=P[n][2]-1;let x=-((v*T)%w);const yy=y+bu*Math.min(1,v/44);for(;x<1600;x+=w)kaw(n,x,yy);const m=M[i];g.fillStyle=m[0];g.fillRect(0,m[1],1600,m[2])});
    /* druty telegraficzne na słupach */
    const vs=U.drzewa[0]*.8,od=940;slup-=vs*dt;if(slup<-od)slup+=od;g.strokeStyle="#0d1626";g.fillStyle="#0d1626";g.lineCap="round";for(let x=slup-od;x<1600+od;x+=od){g.globalAlpha=.85;g.fillRect(x-4,34+bu,8,400);g.fillRect(x-34,50+bu,68,5);g.fillRect(x-26,76+bu,52,5);g.globalAlpha=.6;g.lineWidth=1.3;g.beginPath();for(const[a,y,z]of[[-30,46,66],[30,46,72],[-22,72,64]]){g.moveTo(x+a,y+bu);g.quadraticCurveTo(x+a+od/2,y+z*2+bu,x+a+od,y+bu)}g.stroke()}
    /* drzewa tuż przy torach */
    g.globalAlpha=1;const vd=U.drzewa[0];while(nd<1700){let k;do{k=Math.random()*8|0}while(k==ost);ost=k;D.push([k,nd]);nd+=los(250,620)}nd-=vd*dt;for(let i=D.length;i--;){D[i][1]-=vd*dt;if(D[i][1]<-420)D.splice(i,1)}for(const[k,x]of D)kaw("drzewo"+k,x,U.drzewa[1]+bu);
    /* co jakiś czas mija nas latarnia przy przejeździe */
    nl-=dt;if(nl<0&&!lat){lat={x:1700,k:Math.random()<.7?"#ffc46a":"#6affa8"};try{window.DZW&&DZW.raz("pociag","przejazd",-7,0)}catch(e){}}if(lat){lat.x-=U.skarpa[0]*dt;const x=lat.x,y=150+bu;g.fillStyle="#0a111e";g.fillRect(x-3.5,y,7,300);g.fillRect(x-12,y-4,24,6);const X0=X;X=g;X.globalCompositeOperation="lighter";swiatlo(lat.k,x,y+12,150,130,.42);swiatlo(lat.k,x,y+12,34,30,.9);swiatlo("#ffffff",x,y+12,12,11,1);X=X0;if(x<-160){lat=null;nl=los(24,50)}}
    g.globalCompositeOperation="source-over";g.globalAlpha=1;{const w=P.skarpa[2]-1;for(let x=-((U.skarpa[0]*T)%w);x<1600;x+=w)kaw("skarpa",x,U.skarpa[1]+bu)}
    g.globalCompositeOperation="lighter";g.drawImage(O,0,0,1600,HG);g.globalCompositeOperation="destination-in";g.drawImage(O,0,0,1600,HG);X.drawImage(c,0,0,1600,HG);
    if(lat){X.globalCompositeOperation="lighter";const a=gl3(-160,200,lat.x)*(1-gl3(1300,1660,lat.x));swiatlo(lat.k,lat.x,560,430,190,.13*a)}}},
  /* wskazówki zegarka kieszonkowego (prawdziwa godzina): środek i dwa wektory tarczy */
  zegarek([x,y,a,b,c,d]){return()=>{const t=new Date,se=t.getSeconds()+t.getMilliseconds()/1000,mi=t.getMinutes()+se/60,h=t.getHours()%12+mi/60;X.save();X.transform(a,b,-c,-d,x,y);X.lineCap="round";for(const[k,L,w,q]of[[h/12,.50,.085,"#1a1612"],[mi/60,.78,.055,"#1a1612"],[se/60,.84,.018,"#a01c20"]]){const u=k*TAU;X.strokeStyle=q;X.lineWidth=w;X.beginPath();X.moveTo(-Math.sin(u)*.12,Math.cos(u)*.12);X.lineTo(Math.sin(u)*L,-Math.cos(u)*L);X.stroke()}X.fillStyle="#c9983e";X.beginPath();X.arc(0,0,.055,0,7);X.fill();X.restore()}},
  /* fala rozbija się o skałę: mgiełka i krople lecą w górę i opadają; [x,y,szerokość,wysokość,co ile sekund] */
  bryzgi(...L){const S=L.map(([x,y,w,h,T])=>({x,y,w,h,T,t:-los(0,T),K:[]}));return(s,dt)=>{for(const b of S){b.t+=dt;if(b.t<0)continue;if(!b.K.length)for(let i=0;i<34;i++)b.K.push([los(-.5,.5),los(-.55,.55),los(.45,1),los(.7,1.7),los(0,.22)]);const t=b.t,Z=1.9;if(t>Z){b.t=-los(b.T*.7,b.T*1.4);b.K=[];continue}
     const u=t/Z,m=Math.sin(Math.PI*Math.min(1,u*1.15))*(1-u*.35);for(let i=0;i<5;i++){const c=b.K[i];swiatlo("#c4d2e0",b.x+c[0]*b.w*(1+u*.5),b.y-b.h*(.12+.55*Math.sin(Math.PI*.62*Math.min(1,u*1.3))*c[2])+u*u*b.h*.3,b.w*(.24+.22*u),b.h*(.24+.20*u),.34*m)}
     X.fillStyle="#e6eef6";X.globalAlpha=.8*(1-u*.7);X.beginPath();for(const c of b.K){const q=t-c[4];if(q<0)continue;const x=b.x+c[0]*b.w*.7+c[1]*b.w*q*.9,y=b.y-b.h*c[2]*(2.5*q-1.72*q*q);if(y>b.y+5)continue;X.moveTo(x+c[3],y);X.arc(x,y,c[3],0,7)}X.fill()}}},
  /* zegar pokazujący prawdziwą godzinę i obracające się koła (steampunk) */
  maszyna(o){let im=null;obrazek("zeb-steampunk").then(i=>im=i).catch(()=>{});return s=>{if(!im)return;const M=(a,f)=>{X.save();X.transform(a[2],a[3],a[4],a[5],a[0],a[1]);f();X.restore()};
    for(const g of o.k){const f=s*g.w+g.f;X.save();X.translate(3.5,6);M(g.m,()=>{X.rotate(f);X.globalAlpha=.42;X.drawImage(im,g.s[0]+o.cx,g.s[1],g.s[2],g.s[2],-1.06,-1.06,2.12,2.12)});X.restore();M(g.m,()=>{X.rotate(f);X.globalAlpha=1;X.drawImage(im,g.s[0],g.s[1],g.s[2],g.s[2],-1.06,-1.06,2.12,2.12)})}
    X.globalAlpha=1;for(const p of o.p)X.drawImage(im,p[0],p[1],p[2],p[3],p[4],p[5],p[2],p[3]);
    const d=new Date,mi=d.getMinutes()+(d.getSeconds()+d.getMilliseconds()/1000)/60,h=d.getHours()%12+mi/60,wsk=(a,L,w,c)=>{X.save();X.rotate(-a);X.beginPath();for(const[x,y]of[[-w*.5,-L*.18],[w*.5,-L*.18],[w*.35,L*.55],[w*.95,L*.68],[0,L],[-w*.95,L*.68],[-w*.35,L*.55]])X.lineTo(x,y);X.closePath();X.fillStyle=c;X.fill();X.restore()};
    X.globalAlpha=1;const G=(a,L,w)=>{X.save();X.translate(3,4);M(o.t,()=>wsk(a,L,w,"rgba(120,70,20,.28)"));X.restore();M(o.t,()=>wsk(a,L,w,"#6b4318"))};G(h*TAU/12,.52,.077);G(mi*TAU/60,.8,.062);M(o.t,()=>{X.fillStyle="#c98d3e";X.beginPath();X.arc(0,0,.065,0,7);X.fill();X.fillStyle="#f0c47a";X.beginPath();X.arc(-.012,.016,.028,0,7);X.fill()})}}
 };
 const MOT={wiosna:[["#ff9a3c","#ffd08a"],["#5aa8ff","#cfe6ff"],["#fff6d8","#ffe08a"],["#ff7ab0","#ffd0e4"]],lato:[["#ffd23a","#fff2b0"],["#ff7a2e","#ffc890"],["#5aa8ff","#d6eaff"]]};
 /* co się rusza w którym motywie (dokłada się do cząsteczek z FXT i do masek światła) */
 const AKT={
  sylwester:()=>[...(NOC.sylwester?[AKTY.fajerwerki(40,1560,30,175)]:[]),AKTY.bable([78,418,345,15,9,"#fff0c0",1.5],[1250,408,335,14,8,"#fff0c0",1.4],[10,520,440,15,8,"#fff0c0",1.6])],
  swieta:()=>[...(NOC.swieta?[AKTY.snieg_w_oknie([[[501,-6],[636,-6],[642,150],[600,149],[560,145],[517,140],[510,141]],[[643,-6],[780,-6],[780,139],[772,139],[742,144],[700,149],[651,150]]])]:[]),AKTY.blask([[205,40],[150,120],[250,180],[180,210],[230,95],[120,170],[1270,540],[1335,735],[1245,585],[165,810],[245,835]],"#ffe9b8",[.7,2]),AKTY.lampa(1358,300,330,200,"#ff9a4a",.12,8)],
  jarmark:()=>[AKTY.blask([[770,40],[745,130],[790,155],[760,190],[985,790],[1350,820]],"#fff0c0",[1,3])],
  mikolajki:()=>[AKTY.sanie([62,120]),AKTY.blask([[1085,790],[1030,825],[1150,790],[90,800],[150,790],[1110,470]],"#dfeaff",[1.4,3.6])],
  zima:()=>[AKTY.blask([[1100,330,1290,760],[0,360,150,480],[0,640,200,860],[1090,520,1290,850]],"#dff0ff",[.5,1.4],13)],
  gory:()=>[AKTY.ptaki({n:2,y:[30,110],r:[8,12],kol:"#27303f",v:26,g:1,co:[18,40]}),AKTY.blask([[1100,420,1290,760],[0,420,150,700]],"#ffffff",[.6,1.6],12)],
  zorza:()=>[AKTY.blask([[0,380,160,800],[1100,400,1290,820],[985,855],[1035,840],[1120,860]],"#c8fff0",[.7,1.8],13)],
  walentynki:()=>[AKTY.blask([[1440,250],[1250,365],[1250,640],[150,850],[90,780],[1440,780],[610,240]],"#ffd8e4",[1,2.8])],
  karnawal:()=>[AKTY.dysko(34,20,340,["#ffffff","#ffd0f0","#c8e8ff","#fff0b0"]),AKTY.reflektory([760,-20,-.55,.16,420,62,"#ff5ab0",.20],[1000,-20,.02,.18,420,58,"#3ad0ff",.20],[1180,-20,.35,.16,420,56,"#ffd23a",.18]),AKTY.blask([[385,60],[420,110],[1330,70],[1310,110],[365,130]],"#ffffff",[.4,1.2],20)],
  teleturniej:()=>[AKTY.reflektory([210,-20,.25,.30,900,95,"#6a8cff",.17],[1390,-20,-.25,.30,900,95,"#ffd87a",.15],[1180,-20,.05,.24,840,70,"#6a8cff",.12])],
  marzanna:()=>[AKTY.motyle(3,[0,1600],[300,860],MOT.wiosna),AKTY.ptaki({n:6,y:[40,130],r:[4,6.5],kol:"#3a4450",v:26,co:[12,30]})],
  wiosna:()=>[AKTY.motyle(4,[0,1600],[230,860],MOT.wiosna),AKTY.ptaki({n:5,y:[20,110],r:[4,6.5],kol:"#4a5464",v:28,co:[14,32]})],
  wielkanoc:()=>[AKTY.motyle(3,[0,1600],[180,860],MOT.wiosna)],
  lato:()=>[AKTY.motyle(3,[0,1600],[250,860],MOT.lato),AKTY.ptaki({n:7,y:[25,130],r:[3.5,5.5],kol:"#4a4438",v:36,co:[10,26]})],
  jesien:()=>[AKTY.ptaki({n:9,y:[20,80],r:[4,6],kol:"#4a3a30",v:30,co:[14,34]})],
  kupala:()=>[AKTY.mgla("#9ab4e0",[330,34,.09,5],[470,40,.05,-4])],
  zaduszki:()=>[AKTY.mgla("#8a78b0",[300,46,.13,6],[420,60,.08,-5],[640,80,.06,4]),AKTY.ptaki({n:4,y:[30,130],r:[6,9],kol:"#120c18",v:24,co:[18,40]})],
  halloween:()=>[AKTY.nietoperze(6,[60,250],[9,16]),AKTY.mgla("#8a6ab8",[310,40,.13,6],[420,56,.09,-5]),AKTY.bable([446,712,640,130,16,"#c8ffb0",4])],
  plaza:()=>[AKTY.ptaki({n:4,y:[30,150],r:[7,11],kol:"#f4f7fa",v:30,g:1,co:[9,22],a:.95}),AKTY.zaglowki([260,152,11,5.5],[1250,156,8,-3.6]),AKTY.przyboj(383)],
  las:()=>[AKTY.mgla("#8ad8c0",[250,50,.10,6],[330,44,.09,-5])],
  puszcza:()=>[AKTY.mgla("#5ac8a0",[300,48,.13,5],[400,46,.08,-4])],
  burza:()=>[...(NOC.burza?[AKTY.pioruny({obr:["blysk-lewy","blysk-prawy"],hor:329,lat:[1170,1302],przed:[[[23,299],[29,308],[34,325],[41,331],[117,331],[116,327],[98,327],[104,322],[104,309],[101,298],[77,297],[68,279],[64,280],[66,290],[49,274],[47,298]],[[1254,146],[1252,158],[1249,168],[1240,174],[1230,187],[1233,204],[1219,210],[1217,225],[1230,232],[1221,331],[1263,331],[1267,231],[1281,222],[1281,206],[1267,203],[1272,184],[1267,176],[1256,168],[1256,158]]]})]:[]),AKTY.latarnia(1250,202),AKTY.bryzgi([1068,545,66,56,5],[1300,508,90,56,6.5],[1428,490,70,42,8],[140,664,90,74,6],[1226,784,84,70,7],[1392,716,80,66,9]),AKTY.kregi(26,540,890,"#c4d4e6"),AKTY.ulewa()],
  pustynia:()=>[AKTY.blask([[60,60],[260,40],[520,70],[760,30],[1180,60],[1240,110]],"#fff2e0",[2,5],12)],
  nocne:()=>[AKTY.satelita([20,190])],kosmos:()=>[AKTY.satelita([15,190],[12,28]),AKTY.lampki([1117,72,16,"#ff5a4a",3.2])],
  kosmos2:()=>[AKTY.satelita([15,250],[16,34])],
  stacja:()=>[AKTY.satelita([20,230],[8,20]),AKTY.lampki([1004,861,20,"#5ae8ff",3.4],[1062,846,20,"#5ae8ff",4.1],[30,852,20,"#5ae8ff",3.7],[1010,415,9,"#ff6a5a",2.3],[1060,430,9,"#ffd24a",2.9],[1040,410,9,"#6affb0",3.7])],
  mars:()=>[AKTY.wir(120,560,300,86),AKTY.wir(1420,1130,272,60),AKTY.lampki([1050,452,20,"#ffffff",3.6],[1236,500,12,"#ff7a5a",2.6]),AKTY.satelita([15,60],[20,44])],
  cyberpunk:()=>[AKTY.pojazdy([-20,70,470,250,15,5,"#5ae8ff"],[620,240,1620,30,21,4.5,"#ff5ad0"],[1620,130,980,270,17,4,"#ffe05a"],[760,120,700,330,24,3,"#ffffff"],[1300,20,1010,330,19,4,"#6affd8"]),AKTY.kregi(14,420,890,"#d8f0ff")],
  synthwave:()=>[AKTY.pojazdy([80,250,300,236,26,2.6,"#5af0ff"],[1500,250,1240,238,30,2.6,"#ff6ae0"]),AKTY.satelita([20,110],[14,30])],
  arcade:()=>[AKTY.blask([[1095,270],[30,260],[150,185],[1240,185],[1440,185],[560,185]],"#ffe6ff",[.9,2.4],22)],
  night:()=>[],retro:()=>[AKTY.blask([[1095,500],[62,860],[180,866],[978,860],[1090,850],[50,540]],"#ffffff",[.6,1.6],20)],
  szachy:()=>[AKTY.lampa(760,420,720,420,"#ffb878",.10,46),AKTY.blask([[1130,395],[1058,340],[70,300],[1140,610],[1105,790],[25,370]],"#fff0d8",[1.4,3.4])],
  felt:()=>[AKTY.lampa(640,430,760,430,"#fff0c0",.10,52),AKTY.blask([[1060,235],[1110,290],[1125,470],[1135,560],[80,330],[930,820],[1020,810],[1100,800]],"#fff6dc",[1.2,3])],
  wood:()=>[AKTY.lampa(760,420,760,420,"#ffd8a0",.08,30)],
  biblioteka:()=>[AKTY.blask([[1262,140],[1262,300],[1070,390],[155,410]],"#ffe8c0",[1.8,4.4],15)],
  steampunk:()=>NOC.steampunk?[AKTY.maszyna(@@maszyna@@)]:[],
  shire:()=>[AKTY.motyle(3,[0,1600],[380,880],MOT.lato),AKTY.ptaki({n:5,y:[30,170],r:[4,6.5],kol:"#4a5a6a",v:26,co:[14,30]})],
  rivendell:()=>[AKTY.ptaki({n:4,y:[25,120],r:[5,8],kol:"#fdf6ea",v:24,g:1,co:[12,30],a:.9})],
  rohan:()=>[AKTY.ptaki({n:2,y:[40,170],r:[10,15],kol:"#3a342c",v:24,g:1,co:[12,30]})],
  gondor:()=>[AKTY.ptaki({n:5,y:[40,190],r:[6,9],kol:"#fbf8fa",v:26,g:1,co:[10,24],a:.92})],
  ithilien:()=>[AKTY.motyle(4,[0,1600],[330,870],MOT.wiosna),AKTY.ptaki({n:4,y:[30,90],r:[4,6],kol:"#3a4a40",v:26,co:[16,34]})],
  przystanie:()=>[AKTY.ptaki({n:6,y:[60,190],r:[7,11],kol:"#fff6ee",v:24,g:1,co:[7,18],a:.92})],
  emynmuil:()=>[AKTY.mgla("#a8a4cc",[270,56,.15,7],[440,70,.10,-6],[640,80,.07,5]),AKTY.ptaki({n:3,y:[50,170],r:[8,12],kol:"#17142a",v:22,g:1,co:[14,32]})],
  bagna:()=>[AKTY.mgla("#8fb89a",[300,50,.12,5],[450,60,.09,-5],[620,70,.07,4])],
  mordor:()=>[AKTY.ptaki({n:1,y:[60,150],r:[24,32],kol:"#120404",v:30,g:1,co:[12,26],a:.92})],
  isengard:()=>[AKTY.ptaki({n:9,y:[40,140],r:[5,8],kol:"#1a0806",v:30,co:[12,28]})],
  moria:()=>[AKTY.blask([[1205,632],[1190,642],[1222,644],[1132,703],[1160,706]],"#ffdf90",[1,2.6],15),AKTY.mgla("#c86a40",[300,40,.08,6],[560,80,.05,-5])],
  helmowy:()=>[AKTY.kregi(20,320,880),AKTY.mgla("#7a86a8",[320,44,.10,8])],
  szaruga:()=>[AKTY.kregi(20,340,880),AKTY.mgla("#8a94a8",[290,46,.10,7])],
  bree:()=>[AKTY.mgla("#c8a078",[310,36,.08,5])],
  grabow:()=>[AKTY.basen(1213,549,162,56,84,1220,474,104),AKTY.ptaki({n:6,y:[14,60],r:[4,7],kol:"#55606e",v:32,co:[8,20]}),AKTY.motyle(2,[0,1600],[420,860],MOT.wiosna)],
  niepodleglosc:()=>[AKTY.ptaki({n:7,y:[30,120],r:[4,6.5],kol:"#3a2c3c",v:28,co:[12,28]})],
  pociag:()=>[AKTY.pociag(@@kraj@@,@@krajust@@),...(NOC.pociag?[AKTY.zegarek(@@zegarek@@)]:[]),AKTY.blask([[1214,585],[70,585],[1232,742],[1373,470],[352,125],[1056,125]],"#ffe6b0",[1.6,4])],
  fantasy:()=>[AKTY.motyle(4,[0,1600],[480,870],MOT.lato),AKTY.ptaki({n:4,y:[40,190],r:[5,8],kol:"#fdfdff",v:26,g:1,co:[10,24],a:.95}),AKTY.blask([[1130,850],[1165,845],[1010,860],[1215,790],[1190,20]],"#fff0b0",[.8,2],19)],
  lorien:()=>[AKTY.mgla("#8ac0e0",[600,60,.08,5])]
 };
 let akty=[];
 function aktyRys(s,dt){if(!akty.length)return;X.setTransform(skala.k,0,0,skala.k,skala.x,skala.y);for(const a of akty){X.globalAlpha=1;a(s,dt);X.globalCompositeOperation="source-over"}X.setTransform(1,0,0,1,0,0)}
 /* ---- życie na planszy (płótno między planszą a polami, współrzędne w promilach planszy) ---- */
 const PZ=@@plzyc@@,PZB=@@zebypl@@,NR=[[118,118],[882,118],[882,882],[118,882]];
 let plz=null,plzT="",plzK=0,plzE=[],plzN=0;
 /* świecące części planszy wycięte z jej obrazka (lawa, neony): trzy plamy, każda pulsuje we własnym rytmie */
 function zarPl(prog,moc,T=.5){let W3=null;const im=p3.querySelector(".p3a");(async()=>{try{await im.decode();const n=640,o=document.createElement("canvas");o.width=o.height=n;const g=o.getContext("2d",{willReadFrequently:true});g.drawImage(im,0,0,n,n);const d=g.getImageData(0,0,n,n),L=[0,1,2].map(()=>new ImageData(n,n)),f=[los(0,6),los(0,6),los(0,6)];
   for(let i=0;i<d.data.length;i+=4){const r=d.data[i],b=d.data[i+2],q=d.data[i+1],a=d.data[i+3]>200?prog(r/255,q/255,b/255):0;if(a<=.02)continue;const x=(i/4)%n/n,y=((i/4)/n|0)/n;let w=[0,1,2].map(k=>Math.max(.02,.5+.5*Math.sin(x*(5+k*2)+f[k]+k*2.1)*Math.cos(y*(6-k)+f[(k+1)%3]))),s=w[0]+w[1]+w[2];for(let k=0;k<3;k++){const e=L[k].data;e[i]=Math.min(255,r*1.15+50);e[i+1]=Math.min(255,q*1.15+50);e[i+2]=Math.min(255,b*1.15+40);e[i+3]=255*Math.min(1,a)*w[k]/s}}
   W3=L.map(l=>{const c=document.createElement("canvas"),h=document.createElement("canvas");c.width=c.height=n;c.getContext("2d").putImageData(l,0,0);h.width=h.height=n/4;const z=h.getContext("2d");z.imageSmoothingQuality="high";z.drawImage(c,0,0,n/4,n/4);return[c,h]})}catch(e){}})();
  return s=>{if(!W3)return;W3.forEach(([c,h],k)=>{const a=moc*(.5+.5*Math.sin(s*T*(1+.23*k)+k*2.1));X.globalAlpha=a;X.drawImage(c,0,0,1000,1000);X.globalAlpha=Math.min(1,a*1.2);X.drawImage(h,0,0,1000,1000)})}}
 const PLA={
  lampki(P,K,r=15){return s=>P.forEach(([x,y],i)=>swiatlo(K[i%K.length],x,y,r,r,.12+.78*Math.pow(.5+.5*Math.sin(s*(.7+(i*.37%1)*.9)+i*2.4),2)))},
  bieg(P,c,r=17){const n=P.length;return s=>P.forEach(([x,y],i)=>swiatlo(c,x,y,r,r,.10+.80*Math.pow(.5+.5*Math.cos(TAU*(i/n*8-s*.16)),3)))},
  gwiazdy(P,c="#ffffff"){return s=>P.forEach(([x,y],i)=>swiatlo(c,x,y,7,7,.95*Math.pow(Math.max(0,Math.sin(s*(.35+(i*.53%1)*.5)+i*1.9)),2)))},
  rogi(K,r=70,m=.30,T=.6,P=NR){return s=>P.forEach(([x,y],i)=>swiatlo(K[i%K.length],x,y,r,r,m*(.62+.38*Math.sin(s*T+i*1.7))))},
  swiece(P){return s=>P.forEach(([x,y,c],i)=>{const q=.62+.2*Math.sin(s*2.1+i*3)+.18*Math.sin(s*5.3+i*1.3)*Math.sin(s*.7+i);swiatlo(c,x,y,34,34,.55*q);swiatlo("#fff4d0",x,y,10,10,.7*q)})},
  /* cienie liści albo chmur przesuwające się po planszy */
  cienie(kol,moc,gest=70,r=[26,60],v=1){const n=256,mk=z=>{const o=document.createElement("canvas");o.width=o.height=n;const g=o.getContext("2d");for(let i=0;i<gest;i++){const x=los(0,n),y=los(0,n),R=los(r[0],r[1])/4.2,a=los(0,3);for(const dx of[-n,0,n])for(const dy of[-n,0,n]){g.save();g.translate(x+dx,y+dy);g.rotate(a);g.scale(1,z);const d=g.createRadialGradient(0,0,0,0,0,R);d.addColorStop(0,kol+"cc");d.addColorStop(.55,kol+"88");d.addColorStop(1,kol+"00");g.fillStyle=d;g.fillRect(-R,-R,2*R,2*R);g.restore()}}return o},A=[mk(.45),mk(.6)];
   return s=>{X.save();X.beginPath();X.rect(48,48,904,904);X.clip();A.forEach((o,k)=>{X.globalAlpha=moc;const q=1050,x=Math.sin(s*(.10+.03*k)*v+k*2)*62+s*2.2*v*(k?1:.6),y=Math.cos(s*(.08+.03*k)*v+k)*34;for(let i=-1;i<2;i++)X.drawImage(o,((x%q)+q)%q+(i-1)*q+30,y-25,q,q);X.globalAlpha=moc});X.restore()}},
  /* deszcz pada na planszę: drobne kręgi i odpryski (pod polami, więc nie zasłaniają gry) */
  krople(n,c="#dbe8f8"){const K=Array.from({length:n},()=>[los(60,940),los(60,940),-los(0,.9),los(6,15)]);return(s,dt)=>{X.strokeStyle=X.fillStyle=c;for(const k of K){k[2]+=dt*1.9;const t=k[2];if(t<0)continue;if(t>1){k[0]=los(60,940);k[1]=los(60,940);k[2]=-los(0,.8);k[3]=los(6,15);continue}X.globalAlpha=.42*(1-t);X.lineWidth=1.5*(1-t*.6);X.beginPath();X.arc(k[0],k[1],1+k[3]*t,0,7);X.stroke();if(t<.3){X.globalAlpha=.55*(1-t/.3);X.beginPath();for(let i=0;i<4;i++){const a=k[3]+i*1.7,r=k[3]*.75*t/.3;X.moveTo(k[0]+Math.cos(a)*r+1.1,k[1]+Math.sin(a)*r);X.arc(k[0]+Math.cos(a)*r,k[1]+Math.sin(a)*r,1.1,0,7)}X.fill()}}}},
  /* błysk pioruna rozjaśnia całą planszę razem z ramą */
  odblask(c,m){let o=null;const im=p3.querySelector(".p3a");im.decode().then(()=>{o=document.createElement("canvas");o.width=o.height=500;const g=o.getContext("2d");g.drawImage(im,0,0,500,500);g.globalCompositeOperation="source-in";g.fillStyle=c;g.fillRect(0,0,500,500)}).catch(()=>{});return()=>{if(o&&BU.bl>.02){X.globalAlpha=m*BU.bl;X.drawImage(o,0,0,1000,1000)}}},
  zeby(){let im=null;im3("zeby-"+TBL).then(i=>im=i).catch(()=>{});return s=>{if(!im)return;const u=1/1.28;for(const[x,y,w,a,b]of PZB.p)X.drawImage(im,x,y,w,w,a*u,b*u,w*u,w*u);for(const[x,y,r,a,b,q,w,f]of PZB.k){X.save();X.translate(x*u,y*u);X.rotate(f+s*.16*w);X.drawImage(im,a,b,q,q,-r*u,-r*u,2*r*u,2*r*u);X.restore()}}}
 };
 const lawa=(r,g,b)=>gl3(.55,.85,r)*gl3(.22,.45,r-b),neony=(r,g,b)=>{const M=Math.max(r,g,b),m=Math.min(r,g,b);return gl3(.62,.9,M)*gl3(.25,.5,M-m)},zlRogi=[[70,70,190,190],[810,70,930,190],[810,810,930,930],[70,810,190,930]],LIS="#0c2408";
 const PLE={
  swieta:()=>[PLA.lampki(PZ.swieta,["#ffe9a8","#ffd27a","#fff4d8"]),AKTY.blask([[90,72],[70,95],[880,90],[905,115],[895,905],[75,890]],"#fff0d0",[1.4,3.6],26)],
  jarmark:()=>[PLA.lampki(PZ.jarmark,["#ffe9a8","#ffcf70","#fff4d8"])],mikolajki:()=>[AKTY.blask(zlRogi,"#fff4e0",[1,2.6],26)],
  karnawal:()=>[PLA.bieg(PZ.karnawal,"#ffe9a0"),AKTY.blask(zlRogi,"#ffffff",[1.2,3],24)],teleturniej:()=>[PLA.bieg(PZ.teleturniej,"#ffe9a0"),AKTY.blask(zlRogi,"#fff0b0",[1.2,3],26)],
  sylwester:()=>[PLA.gwiazdy(PZ.sylwester,"#fff2c8"),AKTY.blask(zlRogi,"#fff0c0",[.8,2.2],28)],
  kosmos:()=>[PLA.gwiazdy(PZ.kosmos)],kosmos2:()=>[PLA.gwiazdy(PZ.kosmos2)],nocne:()=>[PLA.gwiazdy(PZ.nocne),AKTY.blask(zlRogi,"#fff4c8",[1.6,4],22)],kupala:()=>[PLA.gwiazdy(PZ.kupala)],lorien:()=>[PLA.gwiazdy(PZ.lorien,"#d8f4ff"),PLA.cienie("#041a18",.10,60)],
  mordor:()=>[zarPl(lawa,.62,.55)],czarnadziura:()=>[zarPl(lawa,.55,.5)],isengard:()=>[zarPl(lawa,.5,.6),PLA.zeby()],steampunk:()=>[PLA.zeby(),AKTY.blask(zlRogi,"#ffe6b0",[2,5],22)],
  night:()=>[zarPl(neony,.6,.8)],arcade:()=>[zarPl(neony,.6,.9)],synthwave:()=>[zarPl(neony,.6,.8)],cyberpunk:()=>[zarPl(neony,.6,1)],stacja:()=>[zarPl(neony,.55,.7)],
  las:()=>[PLA.rogi(["#6affa8","#5affd8"],78,.34)],puszcza:()=>[PLA.rogi(["#5affd8","#8aff7a"],82,.38)],bagna:()=>[PLA.rogi(["#a8ffb0"],78,.30)],moria:()=>[PLA.rogi(["#7ad8ff"],62,.42,.5)],zorza:()=>[PLA.rogi(["#5affc0","#b08aff"],80,.34,.55),AKTY.blask([[80,80,920,920]],"#ffffff",[.7,1.8],16)],
  zima:()=>[AKTY.blask([[70,70,930,930]],"#ffffff",[.4,1.1],18)],gory:()=>[AKTY.blask([[70,70,930,930]],"#ffffff",[.5,1.3],17)],
  zaduszki:()=>[PLA.swiece(plSwiece())],
  biblioteka:()=>[AKTY.blask(zlRogi,"#ffe8b8",[1.4,3.6],22)],wood:()=>[AKTY.blask(zlRogi,"#ffe8c8",[1.4,3.6],22)],pustynia:()=>[AKTY.blask(zlRogi,"#fff2c0",[1.4,3.6],22),PLA.cienie("#5a2a08",.05,26,[90,170],.7)],szachy:()=>[AKTY.blask(zlRogi,"#ffe8b8",[1.6,4],22)],felt:()=>[AKTY.blask(zlRogi,"#ffffff",[1.6,4],22)],
  bree:()=>[AKTY.blask(zlRogi,"#ffe0a0",[1.4,3.6],24)],helmowy:()=>[AKTY.blask(zlRogi,"#f0f4ff",[1.6,4],24)],rohan:()=>[AKTY.blask(zlRogi,"#fff0c0",[1.8,4.4],22),PLA.cienie("#10240a",.09,14,[150,260],.8)],burza:()=>[PLA.krople(46),PLA.cienie("#04080f",.10,14,[150,260],1),PLA.odblask("#cddaff",.24)],
  gondor:()=>[AKTY.blask(zlRogi,"#ffffff",[1.8,4.4],22),PLA.cienie("#3a3450",.07,14,[150,260],.8)],rivendell:()=>[AKTY.blask(zlRogi,"#cfe4ff",[1.8,4.4],22),PLA.cienie("#4a2a10",.06,60)],przystanie:()=>[AKTY.blask(zlRogi,"#fff0e4",[1.6,4],22),PLA.cienie("#1a1a48",.06,16,[130,230],.8)],
  pociag:()=>[AKTY.blask(zlRogi,"#ffe2a8",[1.6,4],24)],fantasy:()=>[AKTY.blask(zlRogi,"#fff2b0",[.6,1.7],28)],niepodleglosc:()=>[AKTY.blask(zlRogi,"#ffffff",[2,5],22)],walentynki:()=>[AKTY.blask([[70,70,930,930]],"#fff0f4",[.9,2.4],17)],halloween:()=>[PLA.rogi(["#ff9a3a"],84,.34,1.1,[[882,882],[118,882]]),PLA.cienie("#0a0414",.12,14,[150,260],.8)],
  plaza:()=>[PLA.cienie("#4a3208",.075,54,[40,90],1),AKTY.blask([[70,70,930,930]],"#ffffff",[1.2,3],15)],lato:()=>[PLA.cienie("#6a3a04",.07,62)],wiosna:()=>[PLA.cienie(LIS,.075,66)],marzanna:()=>[PLA.cienie(LIS,.075,60)],wielkanoc:()=>[PLA.cienie("#4a3a10",.07,66)],shire:()=>[PLA.cienie(LIS,.085,66)],ithilien:()=>[PLA.cienie(LIS,.10,66)],grabow:()=>[PLA.cienie("#2a0804",.08,60)],jesien:()=>[PLA.cienie("#200a02",.09,66)],
  szaruga:()=>[PLA.cienie("#05080e",.11,14,[150,260],1)],emynmuil:()=>[PLA.cienie("#08061a",.12,14,[150,260],1)],mars:()=>[PLA.cienie("#2a0a02",.08,16,[130,240],1.2)]
 };
 function plSwiece(){return[[198,152,"#ffd070"],[152,196,"#ff7060"]].flatMap(([x,y,c])=>[[x,y,c],[1000-y,x,c],[1000-x,1000-y,c],[y,1000-x,c]])}
 function plzStart(t){if(plz)plz.getContext("2d").clearRect(0,0,1000,1000);plzE=[];plzT="";if(window.LEKKO||!stg||!PLE[t]||!RUCH||CICHO||!PL["plansza-"+t])return;plzT=t}
 function plzRys(s,dt){plzN+=dt;if(!plzT||plzN<.055||mam3!=plzT||!document.body.classList.contains("p3")||!document.body.classList.contains("ingame"))return;const d=Math.min(.12,plzN);plzN=0;
  if(!plz){plz=document.createElement("canvas");plz.className="p3z";plz.width=plz.height=1000;p3.querySelector(".p3a").after(plz)}if(!plzE.length)plzE=PLE[plzT]();
  const x0=X,Q0=Q;X=plz.getContext("2d");Q=1;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.clearRect(0,0,1000,1000);try{for(const e of plzE){X.globalAlpha=1;e(s,d);X.globalCompositeOperation="source-over"}}finally{X=x0;Q=Q0}}
