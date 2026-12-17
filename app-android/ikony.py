# ikony aplikacji z game/icon.png
from PIL import Image,ImageDraw
import math,os
I=Image.open('../game/icon.png').convert('RGBA')
def zap(im,d,n):os.makedirs('res/'+d,exist_ok=True);im.save(f'res/{d}/{n}.png',optimize=True)
for d,w in(('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):zap(I.resize((w,w),Image.LANCZOS),'mipmap-'+d,'ic_launcher')
p=Image.new('RGBA',(432,432));k=I.resize((272,272),Image.LANCZOS);p.alpha_composite(k,(80,80));zap(p,'mipmap-xxxhdpi','ic_przod')
S=8;m=Image.new('RGBA',(72*S,72*S));dr=ImageDraw.Draw(m)
for a in range(0,360,60):
    r=math.radians(a+30);x,y=2.6*S*math.cos(r),2.6*S*math.sin(r);R=30*S;dr.pieslice((36*S+x-R,36*S+y-R,36*S+x+R,36*S+y+R),a+1,a+59,fill='white')
zap(m.resize((72,72),Image.LANCZOS),'drawable-xxhdpi','ic_powiadomienie')
