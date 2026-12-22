"""Okrągłe miniatury etapów na mapę (arkusz 10 × 1). Użycie: python3 wyprawa/malarz/medaliony.py (po zbudowaniu gry, gdy tła leżą w grafika/artefakt/grafika)"""
import cv2,numpy as np,pathlib
R=pathlib.Path(__file__).resolve().parents[2];S=224
KD=dict(shire=(640,170,470),bree=(1000,150,560),rivendell=(960,30,640),moria=(330,150,620),lorien=(740,60,640),emynmuil=(300,80,620),bagna=(980,60,640),ithilien=(960,190,520),mordor=(330,40,640),przystanie=(900,110,560))
o=[]
for k,(x,y,s) in KD.items():
    i=cv2.imread(str(R/f"grafika/artefakt/grafika/tlo-{k}.webp"));i=cv2.resize(i,(1600,900),interpolation=cv2.INTER_AREA);q=cv2.resize(i[y:y+s,x:x+s],(S,S),interpolation=cv2.INTER_AREA).astype(np.float32);q=np.clip((q-128)*1.08+134,0,255);o.append(q.astype(np.uint8))
cv2.imwrite(str(R/"wyprawa/obrazy/medaliony.webp"),np.hstack(o),[cv2.IMWRITE_WEBP_QUALITY,84])
