import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,importlib
from mathutils import Vector
import bpy
SC={}
for f in('sc_a','sc_b','sc_c','sc_d','sc_e','sc_f','sc_g'):SC.update({k[2:]:v for k,v in vars(importlib.import_module(f)).items() if k.startswith('s_')})
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'wbudowane');LJ=W+'/lights.json';BJ=W+'/bledne.json'   # od 3.28.0 w repozytorium
NAZ=sys.argv[1:];out=json.load(open(LJ)) if NAZ else {};bl=[]   # z nazwami: tylko dopisuje wybrane sceny
for n,fn in SC.items():
    if n=='czarnadziura' or NAZ and n not in NAZ:continue
    kit.reset(sum(map(ord,n)));fn();o=kit.S.camera;bpy.context.view_layer.update();M=o.matrix_world.inverted();f=o.data.lens/36;L=[]
    for q in bpy.data.objects:
        if q.type=='LIGHT' and q.data.type=='POINT':
            c=q.data.color
            if n=='bagna' and c[1]>.9 and c[0]<.8:
                p=M@q.matrix_world.translation;x=(p.x/-p.z*f+.5)*1600;y=(.5-p.y/-p.z*f*16/9)*900;
                if -60<x<1660:bl.append([round(x),round(y),round(min(26,max(7,120/-p.z)))])
                continue
            if not(c[0]>.9 and c[1]<.75 and c[2]<.5):continue
            p=M@q.matrix_world.translation
            if p.z>-.5:continue
            x=(p.x/-p.z*f+.5)*1600;y=(.5-p.y/-p.z*f*16/9)*900;r=(q.data.energy**.5)*9/-p.z*1.0
            if -60<x<1660 and -60<y<960 and r>4:L.append([round(x),round(y),round(min(r,46))])
    L.sort(key=lambda a:-a[2]);out[n]=L[:14]
out['biblioteka']=[[128,155,16],[70,235,18],[1322,178,18]];out['biblioteka']=[[round(a/1.2),round(b/1.2),r] for a,b,r in out['biblioteka']]
json.dump(bl,open(BJ,'w')) if not NAZ else None;out.pop('shire',None);out.pop('rohan',None)
json.dump({k:v for k,v in out.items() if v},open(LJ,'w'));print({k:len(v) for k,v in out.items() if v})
