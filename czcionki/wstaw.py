"""Wkleja czcionki do game/index.html (między znacznikami „CZCIONKI”), żeby gra wyglądała tak samo bez internetu i w Claude,
gdzie czcionki z serwerów Google się nie wczytują.  python3 czcionki/wstaw.py"""
import base64,pathlib,re
R=pathlib.Path(__file__).resolve().parent;P=R.parent/'game'/'index.html'
LAT='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
EXT='U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
css=''
for rodz,plik,waga in(('Baloo 2','baloo-2','400 800'),('Nunito','nunito','200 1000'),('Lora','lora','400 700'),('Press Start 2P','press-start-2p','400')):
    for z,u in(('latin-ext',EXT),('latin',LAT)):
        f=R/f"{plik}-{z}-{'400' if waga=='400' else 'wght'}-normal.woff2";css+=f"@font-face{{font-family:'{rodz}';font-style:normal;font-display:block;font-weight:{waga};src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()}) format('woff2');unicode-range:{u}}}\n"
blok='<!-- CZCIONKI: czcionki/wstaw.py --><style>\n'+css+'</style><!-- /CZCIONKI -->'
s=P.read_text(encoding='utf-8');wz=re.compile(r'<!-- CZCIONKI:.*?<!-- /CZCIONKI -->',re.S)
if wz.search(s):s=wz.sub(lambda m:blok,s,1)
else:
    a=s.index('<link rel="preconnect" href="https://fonts.googleapis.com">');b=s.index('rel="stylesheet">',a)+len('rel="stylesheet">');s=s[:a]+blok+s[b:]
P.write_text(s,encoding='utf-8');print('czcionki',len(css)//1024,'KB, gra',len(s)//1024,'KB')
