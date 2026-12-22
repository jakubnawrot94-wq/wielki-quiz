#!/usr/bin/env python3
"""Ikona z ikona.svg: wyprawa/gra/icon.png (512) oraz ikony aplikacji na Windows (wyprawa/ikona/icon.png, icon.ico) i Androida (wyprawa/ikona/res)."""
import pathlib
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
W=pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=512,height=512));g.set_content('<style>body{margin:0}svg{display:block;width:512px}</style>'+(W/'ikona.svg').read_text());g.screenshot(path=str(W/'icon.png'),omit_background=True);b.close()
I=Image.open(W/'icon.png').convert('RGBA');I.quantize(200,method=2).save(W.parent/'gra/icon.png',optimize=True) if 0 else I.save(W.parent/'gra/icon.png',optimize=True);I.save(W/'icon.png',optimize=True)
I.save(W/'icon.ico',sizes=[(x,x) for x in(16,24,32,48,64,128,256)])
def zap(im,d,n):(W/'res'/d).mkdir(parents=True,exist_ok=True);im.save(W/'res'/d/f'{n}.png',optimize=True)
for d,w in(('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):zap(I.resize((w,w),Image.LANCZOS),'mipmap-'+d,'ic_launcher')
Image.new("RGB",(432,432),"#1a110a").save(W/"res/mipmap-xxxhdpi/ic_tlo.png",optimize=True);P=Image.new('RGBA',(432,432));P.alpha_composite(I.resize((272,272),Image.LANCZOS),(80,80));zap(P,'mipmap-xxxhdpi','ic_przod')
S=8;m=Image.new('RGBA',(72*S,72*S));d=ImageDraw.Draw(m);d.polygon([(6*S,64*S),(29*S,30*S),(43*S,30*S),(66*S,64*S)],fill='white');d.ellipse((17*S,6*S,55*S,26*S),outline='white',width=5*S);zap(m.resize((72,72),Image.LANCZOS),'drawable-xxhdpi','ic_powiadomienie')
