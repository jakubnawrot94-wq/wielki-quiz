/* Mapa: własny malowany krajobraz (obrazy/mapa.webp), szlak i medaliony w HTML, a nad nimi lekka warstwa WebGL: chmury, cienie chmur, mgła, błyski na wodzie, żar i dym. */
const MAPA=(()=>{
 const T=@szlak@,pt=T.szlak,et=T.etapy,X=1600,Y=1000;let gl=null,cv=null,raf=0,ost=0,U={},gotowa=false;
 const sciezka=(a,b)=>"M"+pt.slice(a,b+1).map(p=>p[0]+" "+p[1]).join("L");
 const POD={shire:"d",bree:"d",rivendell:"l",moria:"p",lorien:"p",emynmuil:"l",bagna:"d",ithilien:"p",mordor:"d"};
 function html(M,S,skok){const done=S?S.st:0,pok=skok!=null?skok:done;
  return `<div class="swiat"><img class="mapaimg" alt="" draggable="false"><canvas class="zywa" aria-hidden="true"></canvas>
  <svg class="szlak" viewBox="0 0 ${X} ${Y}" aria-hidden="true"><path class="cien" d="${sciezka(0,pt.length-1)}"/><path class="dalej" d="${sciezka(et[Math.min(pok,8)],pt.length-1)}"/>${pok>0?`<path class="byl2" d="${sciezka(0,et[Math.min(pok,8)])}"/><path class="byl" d="${sciezka(0,et[Math.min(pok,8)])}"/>`:""}${skok!=null?`<path class="byl2 idzie" pathLength="1" d="${sciezka(et[skok],et[done])}"/><path class="byl idzie" id="odc" pathLength="1" d="${sciezka(et[skok],et[done])}"/>`:""}</svg>
  ${M.map((g,i)=>{const st=i<done?"ok":i==done?"cur":"",[x,y]=pt[et[i]],k=S&&S.stars[i]||0;return `<button class="men ${st} ${POD[g.k]}" data-i="${i}" style="left:${x/X*100}%;top:${y/Y*100}%" ${st=="cur"?"":'tabindex="-1"'} aria-label="${g.n}${st=="ok"?", zaliczone, gwiazdki: "+k:st=="cur"?", następny etap":""}"><i style="background-position:${i/9*100}% 0"></i><b>${g.n}</b>${st=="ok"?`<s>${"★".repeat(k)}<u>${"★".repeat(3-k)}</u></s>`:""}</button>`}).join("")}${skok!=null?'<span class="wedr" id="wedr"></span>':""}</div>`}
 const VS="attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}";
 const FS=`precision highp float;varying vec2 v;uniform sampler2D M;uniform float t;uniform vec2 K;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
float f4(vec2 p){float a=0.,b=.5;for(int i=0;i<4;i++){a+=b*n(p);p=p*2.03+vec2(1.7,3.1);b*=.5;}return a;}
void main(){vec3 m=texture2D(M,v).rgb;vec2 w=v*vec2(4.6,3.)-vec2(t*.028,t*.007);
 float cs=smoothstep(.50,.72,f4(w))*.26,cl=smoothstep(.54,.80,f4(w+vec2(.10,.17)))*.30;
 float mg=m.b*.62*smoothstep(.30,.72,f4(v*vec2(6.,4.)+vec2(-t*.035,t*.012)));
 vec2 e2=min(v,1.-v)*vec2(1.6,1.);float eb=smoothstep(.012,.085,min(e2.x,e2.y));mg*=eb;cl*=eb;
 float bl=smoothstep(.60,.95,n(v*vec2(150.,250.)+vec2(t*.35,-t*.5))*.55+n(v*vec2(110.,300.)-vec2(t*.3,t*.42))*.55)*smoothstep(.42,.66,n(v*vec2(15.,11.)+t*.09))*.34*m.r*eb;
 float la=m.g*(.25+.95*n(v*vec2(52.,34.)+vec2(t*.22,-t*.31)))*(.8+.2*sin(t*1.1+v.x*40.));
 vec2 q=(v-K)*vec2(1.6,1.);float g=-q.y,x=q.x-g*g*1.5-g*.18,s=.008+g*.26,r=f4(vec2(q.x*13.-g*3.,q.y*13.+t*.42));
 float dy=smoothstep(s,s*.15,abs(x+(r-.5)*s*1.7))*smoothstep(-.004,.02,g)*smoothstep(.27,.05,g)*(.45+1.15*r)*.95;
 vec3 kd=mix(vec3(.95,.38,.12),vec3(.17,.14,.15),smoothstep(.0,.055,g));
 float a=1.-(1.-cs)*(1.-cl)*(1.-mg)*(1.-dy);vec3 c=vec3(.93,.95,1.)*cl*.9+vec3(.80,.86,.95)*mg*.9;c=c*(1.-dy)+kd*dy;c+=vec3(1.,.97,.86)*bl+vec3(1.,.36,.07)*la*.55;gl_FragColor=vec4(c,a);}`;
 function ruszaj(){if(gl||!cv)return;try{const lek=window.LEKKO;cv.width=lek?480:800;cv.height=lek?300:500;gl=cv.getContext("webgl",{alpha:true,premultipliedAlpha:true,antialias:false,depth:false,powerPreference:"low-power"});if(!gl)return;
   const sh=(k,s)=>{const o=gl.createShader(k);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o},p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(p);gl.useProgram(p);
   gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);const l=gl.getAttribLocation(p,"p");gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);U={t:gl.getUniformLocation(p,"t"),K:gl.getUniformLocation(p,"K")};gl.uniform2f(U.K,T.krater[0]/X,T.krater[1]/Y);
   OBRAZY.obrazek("mapa-ruch").then(i=>{if(!gl)return;gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());for(const[a,b]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,a,b);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,i);gotowa=true;cv.classList.add("on");raf=requestAnimationFrame(klatka)}).catch(()=>{})}catch(e){gl=null}}
 let wol=0,ile=0;function klatka(t){if(!gl||!cv.isConnected)return stop();raf=requestAnimationFrame(klatka);const d=t-ost;if(d<(window.LEKKO?62:40)||document.hidden)return;ost=t;if(d<900){wol+=d;if(++ile==40){if(wol/ile>150)return stop();wol=ile=0}}gl.uniform1f(U.t,t/1000%4000);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
 function stop(){cancelAnimationFrame(raf);raf=0;if(gl){const e=gl.getExtension("WEBGL_lose_context");if(e)e.loseContext()}gl=null;gotowa=false}
 function wstaw(ram,ruch,nr){stop();cv=ram.querySelector(".zywa");wol=ile=0;const im=ram.querySelector(".mapaimg");OBRAZY.adres("mapa").then(u=>{im.onload=()=>im.classList.add("on");im.src=u}).catch(()=>{});OBRAZY.adres("medaliony").then(u=>ram.style.setProperty("--med",`url("${u}")`)).catch(()=>{});if(ruch)ruszaj();pokaz(ram,nr,1)}
 function pokaz(ram,nr,nagle){const p=pt[et[Math.min(nr,8)]],w=ram.scrollWidth;if(w>ram.clientWidth+4)ram.scrollTo({left:p[0]/X*w-ram.clientWidth/2,behavior:nagle?"instant":"smooth"})}
 /* przejście do następnego etapu: złota linia i światełko suną po szlaku */
 function idz(ram,nr,koniec){const o=ram.querySelector("#odc"),w=ram.querySelector("#wedr");if(!o){koniec();return}if(matchMedia("(prefers-reduced-motion:reduce)").matches){ram.querySelectorAll(".idzie").forEach(x=>x.style.strokeDashoffset=0);w.remove();koniec();return}
  const L=o.getTotalLength(),t0=performance.now()+500,cz=2300;const kr=t=>{if(!w.isConnected)return;let u=Math.max(0,Math.min(1,(t-t0)/cz));u=u*u*(3-2*u);const p=o.getPointAtLength(L*u);w.style.left=p.x/X*100+"%";w.style.top=p.y/Y*100+"%";ram.querySelectorAll(".idzie").forEach(x=>x.style.strokeDashoffset=1-u);const W=ram.scrollWidth;if(W>ram.clientWidth+4)ram.scrollLeft=p.x/X*W-ram.clientWidth/2;if(u<1)requestAnimationFrame(kr);else{w.classList.add("koniec");koniec()}};requestAnimationFrame(kr)}
 return{html,wstaw,stop,idz,pokaz,gra:()=>gotowa}})();
