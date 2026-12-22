// Szuka nowych pytań, które pytają o to samo co wcześniejsze, także innymi słowami i na odwrót (pyta o rzekę zamiast o miasto).
// Użycie: node scripts/powtorki.mjs [ile ostatnich pytań w każdej kategorii sprawdzić, domyślnie 1000] [nr kategorii 0-5]
// Wypisuje kandydatów do obejrzenia, nie wyrok: „ten sam fakt” to pytania, w których odpowiedź na jedno rozwiązuje drugie.
import fs from 'fs';
const s=fs.readFileSync(new URL('../game/index.html',import.meta.url),'utf8'),N=+process.argv[2]||1000,K=process.argv[3];
const wytnij=a=>{const i=s.indexOf(a)+a.length;let d=0,q=0,j=i;for(;j<s.length;j++){const c=s[j];if(q){if(c=='\\')j++;else if(c=='"')q=0;continue}if(c=='"')q=1;else if(c=='[')d++;else if(c==']'&&!--d)break}return eval(s.slice(i,j+1))};
const Q=wytnij('const Q='),A=wytnij('const ADDQ=');A.forEach((L,c)=>L.forEach(x=>Q[c].push(typeof x=='string'?x.split('|'):x)));
const STOP=new Set('the and jest sie lub oraz przez albo tym ktory ktora ktore ktorym roku lat latach pod nad dla czym kim jaki jakim jakiego lezy leza nazywa miescie miasto panstwo panstwie film filmu nosi polski polska polskiego'.split(' '));
const nor=x=>String(x).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l');
const T=x=>nor(x).split(/[^a-z0-9]+/).filter(w=>w&&!STOP.has(w)&&(w.length>2||/\d/.test(w)));
const m=(a,b)=>{if(a==b)return true;if(/^\d/.test(a)||/^\d/.test(b))return false;let k=0;while(k<a.length&&k<b.length&&a[k]==b[k])k++;return k>=Math.max(3,Math.min(a.length,b.length)-2)&&k>=.55*Math.max(a.length,b.length)};
const P=[],inv=new Map,df=new Map;
Q.forEach((L,c)=>L.forEach((q,i)=>{const t=[...new Set(T(q[0]+' '+q[1]))];P.push({c,i,q,t,nowe:i>=L.length-N});const id=P.length-1;new Set(t.map(w=>w.slice(0,3))).forEach(w=>inv.has(w)?inv.get(w).push(id):inv.set(w,[id]));t.forEach(w=>df.set(w.slice(0,5),(df.get(w.slice(0,5))||0)+1))}));
let n=0;
for(let id=0;id<P.length;id++){const p=P[id];if(!p.nowe||K!=null&&p.c!=K)continue;
 const X=T(p.q[0]).filter(w=>df.get(w.slice(0,5))<150),a=T(p.q[1]);if(!X.length||!a.length)continue;
 const L=new Map;[...X,...a].forEach(w=>(inv.get(w.slice(0,3))||[]).forEach(j=>L.set(j,1)));let b=null;
 for(const j of L.keys()){const o=P[j];if(j==id||o.nowe&&j>id)continue;const h=l=>l.filter(w=>o.t.some(z=>m(w,z))).length/l.length,hx=h(X),ha=h(a);if(hx>=(X.length<3?1:.6)&&ha>=.5&&(!b||hx+ha>b[0]))b=[hx+ha,o]}
 if(b){n++;console.log(`${p.c}/${p.i} ${p.q[0]} → ${p.q[1]}   ||   ${b[1].q[0]} → ${b[1].q[1]}`)}}
console.log(`kandydatów: ${n}`);
