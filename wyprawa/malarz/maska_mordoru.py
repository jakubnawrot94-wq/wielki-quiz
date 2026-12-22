#!/usr/bin/env python3
"""Mocniejszy ruch w Mordorze, tylko dla Wyprawy: kłębi się dym nad kraterem, a chmury płyną pełną siłą.
Bierze maskę Wielkiego Quizu (ruch-mordor z game/grafika.js) i zapisuje wyprawa/obrazy/ruch-mordor.webp (BGR: B niebo, G woda, R kołysanie)."""
import base64,json,pathlib,cv2,numpy as np
W=pathlib.Path(__file__).resolve().parents[1];s=(W.parent/"game/grafika.js").read_text();g=json.JSONDecoder().raw_decode(s[s.index("{"):])[0]
d=lambda n:cv2.imdecode(np.frombuffer(base64.b64decode(g[n]),np.uint8),1).astype(np.float32)/255
m=d("ruch-mordor");h,w=m.shape[:2];t=cv2.resize(d("tlo-mordor"),(w,h),interpolation=cv2.INTER_AREA);y,x=np.mgrid[0:h,0:w].astype(np.float32);x=x/w*1600;y=y/h*900
dym=np.clip((1-np.sqrt(((x-640)/400)**2+((y-130)/235)**2))/.45,0,1)*(y<345);iskra=np.clip((t[...,2]-.18)/.25,0,1)   # słup dymu: elipsa nad kraterem, najmocniej tam, gdzie świeci
m[...,0]=np.clip(m[...,0]*1.15,0,1);m[...,2]=np.maximum(m[...,2],cv2.GaussianBlur(dym*(.45+.45*iskra),(0,0),5))
cv2.imwrite(str(W/"obrazy/ruch-mordor.webp"),(m*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,80]);print("ok",m.shape)
