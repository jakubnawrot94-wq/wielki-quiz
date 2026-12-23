// Szuka pytań o ten sam fakt, także napisanych innymi słowami, i sprawdza podstawowe zasady pisania pytań.
// node scripts/duplikaty.mjs [próg, domyślnie 0.8]            – cała pula, najpierw najbardziej podobne pary
// node scripts/duplikaty.mjs 0.55 nowe.txt                    – nowe pytania (wiersze treść|dobra|zła|zła|zła) na tle puli i siebie nawzajem
// Wynik to lista do obejrzenia: od ok. 0.8 to przeważnie to samo pytanie, niżej głównie wspólny temat. Skrypt `powtorki.mjs` wiele z nich pomija.
import fs from 'fs';
const s=fs.readFileSync(new URL('../game/index.html',import.meta.url),'utf8');
const wyt=a=>{const i=s.indexOf(a)+a.length;let d=0,q=0,j=i;for(;j<s.length;j++){const c=s[j];if(q){if(c=='\\')j++;else if(c=='"')q=0;continue}if(c=='"')q=1;else if(c=='[')d++;else if(c==']'&&!--d)break}return eval(s.slice(i,j+1))};
const K=['Geo','Roz','His','Szt','Nau','Spo'],Q0=wyt('const Q='),A=[];const li=K.map(()=>0);
for(const T of[[0,4,1,3,2,5].map(i=>Q0[i]),wyt('const ADDQ=')])T.forEach((L,k)=>(L||[]).forEach(x=>A.push({id:K[k]+li[k]++,q:(typeof x=='string'?x.split('|'):x).slice(0,5).map(String)})));
const prog=+(process.argv[2]||.8),N=process.argv[3]?fs.readFileSync(process.argv[3],'utf8').split('\n').filter(x=>x.trim()).map((l,i)=>({id:'nowe'+(i+1),q:l.trim().split('|')})):null;
const STOP=new Set('jest był była było były który która które których którym którą oraz albo jako jego jej ich nad pod przez przy dla bez więc czyli zwany zwana nazywa nazwa nosi nosił roku rok latach lata wiek wieku ile kto jaki jaka jakie jakim jakiej gdzie kiedy czym inaczej można się nie tak tylko także też został została między'.split(' '));
const tok=x=>{const r=new Set();for(let w of x.toLowerCase().replace(/’/g,'').match(/[\p{L}\d]+/gu)||[]){const d=/^\d+$/.test(w);if(STOP.has(w)||(w.length<3&&!d))continue;w=w.replace(/ł/g,'l').normalize('NFD').replace(/[\u0300-\u036f]/g,'');r.add(d?w:w.length<7?w.slice(0,4):w.slice(0,5))}return r};
const W=N?[...A,...N]:A;for(const x of W){x.o=tok(x.q[1]);x.t=new Set([...tok(x.q[0]),...x.o])}
const df={};for(const x of A)for(const t of x.t)df[t]=(df[t]||0)+1;const idf=t=>Math.log(A.length/(df[t]||1)),sum=S=>{let z=0;for(const t of S)z+=idf(t);return z};
const inv={};W.forEach((x,i)=>{x.s=sum(x.t);for(const t of x.t)if((df[t]||0)<=60)(inv[t]||(inv[t]=[])).push(i)});
const wid=new Set(),R=[];const zaw=(a,b)=>a.size&&[...a].every(t=>b.has(t));
for(const t in inv){const L=inv[t];for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++){const i=L[a],j=L[b];if(N&&j<A.length)continue;const k=i*1e5+j;if(wid.has(k))continue;wid.add(k);const x=W[i],y=W[j],c=[...x.t].filter(t=>y.t.has(t));if(c.length<2)continue;const r=sum(c)/Math.min(x.s,y.s),z=zaw(x.o,y.t)+zaw(y.o,x.t);if(r+.15*z>=prog&&(z||r>=.8))R.push([r+.15*z,x,y])}}
R.sort((a,b)=>b[0]-a[0]);const f=x=>`${x.id}: ${x.q[0]} ${x.q.slice(1).join(' | ')}`.slice(0,170);for(const[r,x,y]of R)console.log(r.toFixed(2),f(x),'\n     ',f(y));
// zasady: dopowiedzenie w nawiasie tylko przy dobrej odpowiedzi zdradza, że to ona; cztery różne odpowiedzi
let z=0;for(const x of N||A){const q=x.q;const bl=q.length!=5||new Set(q.slice(1)).size!=4?'liczba odpowiedzi lub powtórka':/\(/.test(q[1])&&!q.slice(2).some(o=>/\(/.test(o))?'nawias tylko w dobrej odpowiedzi':N&&q[1].length>18&&q[1].length>1.6*Math.max(...q.slice(2).map(o=>o.length))?'dobra odpowiedź dużo dłuższa':'';if(bl){z++;console.log('ZASADY',bl,'–',f(x))}}
console.log(`par: ${R.length}, uwag do zasad: ${z}`);
