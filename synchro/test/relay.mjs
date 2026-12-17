// mini-serwer Nostr do testów: porty z argumentów; sprawdza podpisy i zasady jak prawdziwy (NIP-01)
import {WebSocketServer} from 'ws';import {schnorr} from '@noble/curves/secp256k1.js';import {hexToBytes as B} from '@noble/curves/utils.js';import {createHash} from 'crypto';import http from 'http';
const ST={};
for(const port of process.argv.slice(2).map(Number)){const M=ST[port]={ev:new Map(),wy:0,na:0,off:0,req:[]};new WebSocketServer({port,host:'127.0.0.1'}).on('connection',w=>{if(M.off){w.close();return}
 w.on('message',d=>{const x=JSON.parse(d);const s=o=>{const t=JSON.stringify(o);M.wy+=t.length;w.send(t)};
  if(x[0]=='REQ'){M.req.push(x[2]);let L=[...M.ev.values()].filter(e=>x[2].kinds.includes(e.kind)&&x[2].authors.includes(e.pubkey)&&e.created_at>=(x[2].since||0));L.forEach(e=>s(['EVENT',x[1],e]));s(['EOSE',x[1]])}
  else if(x[0]=='EVENT'){const e=x[1];M.na+=d.length;const id=createHash('sha256').update(JSON.stringify([0,e.pubkey,e.created_at,e.kind,e.tags,e.content])).digest('hex');let ok=id==e.id&&schnorr.verify(B(e.sig),B(e.id),B(e.pubkey)),m=ok?'':'invalid: podpis';
   if(ok&&d.length>65536){ok=false;m='invalid: za duze'}if(ok&&e.created_at>Date.now()/1000+900){ok=false;m='invalid: przyszlosc'}
   if(ok){const k=e.pubkey+e.tags[0][1],o=M.ev.get(k);if(o&&o.created_at>=e.created_at){ok=o.created_at==e.created_at;m='duplicate: mam nowsze'}else M.ev.set(k,e)}s(['OK',e.id,ok,m])}})})}
http.createServer((q,r)=>{const u=new URL(q.url,'http://x');const p=u.searchParams.get('p');if(u.pathname=='/czysc')Object.values(ST).forEach(M=>{M.ev.clear();M.wy=M.na=0;M.off=0;M.req=[]});if(u.pathname=='/zgub')ST[p].ev.clear();if(u.pathname=='/off')ST[p].off=+u.searchParams.get('v');
 r.end(JSON.stringify(Object.fromEntries(Object.entries(ST).map(([k,M])=>[k,{n:M.ev.size,wy:M.wy,na:M.na,naj:Math.max(0,...[...M.ev.values()].map(e=>JSON.stringify(e).length)),d:[...M.ev.values()].map(e=>e.tags[0][1]),req:M.req.length}]))))}).listen(19200,'127.0.0.1');
