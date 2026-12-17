// Wypisuje pytania, w których treść zdradza poprawną odpowiedź (np. „książę o laskowatych nogach” → Laskonogi).
// Użycie: node scripts/zdradza.mjs [plik]   Uruchamiaj po każdym dodaniu pytań. Pozycje z DOBRE są obejrzane i w porządku.
import fs from 'fs';
const plik=process.argv[2]||new URL('../game/index.html',import.meta.url);
const s=fs.readFileSync(plik,'utf8');
const wytnij=a=>{const i=s.indexOf(a)+a.length;let d=0,q=0,j=i;for(;j<s.length;j++){const c=s[j];if(q){if(c=='\\')j++;else if(c=='"')q=0;continue}if(c=='"')q=1;else if(c=='[')d++;else if(c==']'&&!--d)break}return eval(s.slice(i,j+1))};
const nor=x=>String(x).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l');
const STOP=new Set('ktory ktora ktore roku jest byla bylo oraz przez albo miasto rzeka jezioro panstwo pierwszy pierwsza film filmu gra gry'.split(' '));
const slowa=x=>nor(x).split(/[^a-z0-9]+/).filter(x=>x.length>=4&&!STOP.has(x));
const podobne=(a,b)=>{let i=0;while(i<a.length&&i<b.length&&a[i]==b[i])i++;return i>=4&&i>=Math.min(a.length,b.length)*.62||(a.length>=5&&b.includes(a.slice(0,-1)))||(b.length>=5&&a.includes(b.slice(0,-1)))};
const trafia=(q,o)=>{const t=slowa(q);return slowa(o).some(x=>t.some(y=>podobne(x,y)))};
const DOBRE=['Zapora Itaipu','Pierwszy pokój toruński','Wojnę rosyjsko-japońską','Wojnę amerykańsko-hiszpańską','Pierwszym elektronicznym komputerem','Bezpiecznik w instalacji'];
let n=0,w=0;
for(const T of[wytnij('const Q='),wytnij('const ADDQ=')])for(const L of T)for(const x of L||[]){const q=typeof x=='string'?x.split('|'):x;w++;
 if(trafia(q[0],q[1])&&!q.slice(2,5).some(o=>trafia(q[0],o))&&!DOBRE.some(d=>q[0].startsWith(d))){n++;console.log('-',q.slice(0,5).join(' | '))}}
console.log(`sprawdzonych ${w}, do poprawy ${n}`);process.exit(n?1:0);
