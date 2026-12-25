// „Muzyka w tle” na komputerze (3.45.0): prawdziwe okno Electrona zostaje schowane i zminimalizowane, a test mierzy, co wychodzi z głośnika.
// Użycie: xvfb-run -a app/node_modules/electron/dist/electron --no-sandbox synchro/test/tlo_komputer.js [plik gry index.html]; DLUGO=480 – ile sekund w tle bez przerwy
const {app,BrowserWindow,protocol,net}=require('electron'),fs=require('fs'),path=require('path'),os=require('os');
const G=path.resolve(__dirname,'../../game'),PLIK=process.argv.find(a=>/\.html$/.test(a))||path.join(G,'index.html');
app.setPath('userData',fs.mkdtempSync(path.join(os.tmpdir(),'wqtlo-')));app.commandLine.appendSwitch('autoplay-policy','no-user-gesture-required');
const czekaj=ms=>new Promise(r=>setTimeout(r,ms));let zle=0;const ok=(n,w,x)=>{if(!w)zle++;console.log((w?'OK   ':'ŹLE  ')+n+(w?'':' → '+x))};
app.whenReady().then(async()=>{
 const {session}=require('electron');session.defaultSession.protocol.handle('https',r=>{const u=new URL(r.url),i=u.pathname.indexOf('/main/game/');if(u.hostname=='raw.githubusercontent.com'&&i>0){const f=path.join(G,u.pathname.slice(i+11));if(fs.existsSync(f))return new Response(fs.readFileSync(f),{headers:{'access-control-allow-origin':'*'}})}return new Response('',{status:404,headers:{'access-control-allow-origin':'*'}})});
 const w=new BrowserWindow({width:1280,height:720,webPreferences:{contextIsolation:false,nodeIntegration:false,sandbox:false,preload:(()=>{const f=path.join(os.tmpdir(),'wqpre.js');fs.writeFileSync(f,`const c=AudioNode.prototype.connect;window.__an=[];AudioNode.prototype.connect=function(d,...a){if(d instanceof AudioDestinationNode){let n=window.__an.find(x=>x.context===this.context);if(!n){n=this.context.createAnalyser();n.fftSize=32768;window.__an.push(n)}c.call(this,n)}return c.call(this,d,...a)};window.__gl=()=>{let m=0;for(const n of window.__an){const b=new Float32Array(n.fftSize);n.getFloatTimeDomainData(b);let s=0;for(const v of b)s+=v*v;m=Math.max(m,Math.sqrt(s/b.length))}return m}`);return f})()}});
 const js=c=>w.webContents.executeJavaScript(c,true);await w.loadFile(PLIK);await czekaj(2500);await js("setTbl('peron');document.body.click()");await czekaj(6000);
 const glos=async(s)=>{let L=[];for(let i=0;i<s;i++){L.push(await js('__gl()'));await czekaj(1000)}return L};
 const st=async()=>js('({ukryte:document.hidden,gra:DZW.slychac?DZW.slychac():null})');
 if(process.env.DLUGO){const N=+process.env.DLUGO;w.hide();await czekaj(1500);const L=await glos(N),mx=Math.max(...L);let d=0,n=0;for(const v of L){d=v<mx*.004?d+1:0;n=Math.max(n,d)}ok(`${N} s w tle: najdłuższa cisza `+n+' s (oddech muzyki, w tle odgłosy)',n<=4&&(await st()).ukryte,L.map(x=>x.toFixed(3)).join(' '));app.exit(zle?1:0);return}
 let a=await glos(4),m0=Math.max(...a);ok('okno widoczne: muzyka gra',m0>.002,a);
 w.hide();await czekaj(1500);let s=await st(),b=await glos(20);ok('okno schowane: strona naprawdę jest „niewidoczna”',s.ukryte===true,JSON.stringify(s));
 ok('okno schowane przez 20 s: muzyka gra dalej bez przerwy',b.filter(x=>x>m0*.02).length>=18&&w.webContents.isCurrentlyAudible(),b.map(x=>x.toFixed(4)));
 w.show();await czekaj(2500);let c=await glos(3);ok('powrót do okna: muzyka gra i nie gra podwójnie',Math.max(...c)>.002&&Math.max(...c)<m0*3.2,[m0,...c]);
 await js("MUSIC.on&&MUSIC.toggle()");await js("try{localStorage.setItem('wrotov','0')}catch(e){}");
 await js("MUSIC.on||MUSIC.toggle()");
 const sw=await js(`(async()=>{document.getElementById('set').click();await new Promise(r=>setTimeout(r,500));const b=document.getElementById('mtlo');if(!b)return null;const t=[b.textContent,b.nextElementSibling.textContent,b.getBoundingClientRect().width];b.click();return [...t,b.textContent,localStorage.getItem('wrmtlo')]})()`);
 ok('przełącznik w Ustawieniach jest i działa',sw&&sw[0]=='Wł.'&&sw[2]>10&&sw[3]=='Wył.'&&sw[4]=='0',JSON.stringify(sw));
 if(sw){w.hide();await czekaj(4500);b=await glos(3);ok('po wyłączeniu przełącznika schowana gra milczy',Math.max(...b)<m0*.02,b);w.show();await czekaj(2500);c=await glos(3);ok('a po powrocie znowu gra',Math.max(...c)>.002,c);
  await js("document.getElementById('mtlo').click()");}
 // zapasowa muzyka grana na żywo (gdy pliku nie da się pobrać)
 await js("window.DZW0=window.DZW;window.DZW=null;MUSIC.start()");await czekaj(3500);await js("window.DZW=DZW0;DZW0.start(false);window.DZW=null");await czekaj(2500);a=await glos(6);w.hide();await czekaj(3000);b=await glos(16);
 ok('muzyka zapasowa też gra w tle bez dziur',Math.max(...a)>.0005&&b.filter(x=>x>Math.max(...a)*.01).length>=14,JSON.stringify({a:a.map(x=>x.toFixed(4)),b:b.map(x=>x.toFixed(4))}));
 console.log(zle?'SĄ BŁĘDY: '+zle:'WSZYSTKO OK');app.exit(zle?1:0)});
setTimeout(()=>{console.log('PRZEKROCZONY CZAS');app.exit(2)},process.env.DLUGO?(+process.env.DLUGO+60)*1000:170000);
