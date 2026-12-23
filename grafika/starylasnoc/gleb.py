import os,onnxruntime as ort,numpy as np,cv2
s=ort.InferenceSession('model-f6b98070.onnx');i=s.get_inputs()[0];print(i.name,i.shape)
im=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/starylas.webp'))
def d(a):
    x=cv2.cvtColor(cv2.resize(a,(384,384),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)/255
    o=s.run(None,{i.name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0];return cv2.resize(o,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
G=d(im);G=(G-G.min())/(G.max()-G.min());S=np.zeros_like(G);W=np.zeros_like(G)
for cw,ch in((1024,1152),(768,768)):
    for x in np.linspace(0,2048-cw,5 if cw==1024 else 6).astype(int):
        for y in np.linspace(0,1152-ch,1 if ch==1152 else 3).astype(int):
            q=d(im[y:y+ch,x:x+cw]);g=G[y:y+ch,x:x+cw];A=np.vstack([q.ravel(),np.ones(q.size)]).T[::37];k,b=np.linalg.lstsq(A,g.ravel()[::37],rcond=None)[0];q=q*k+b
            w=np.outer(np.hanning(ch+2)[1:-1],np.hanning(cw+2)[1:-1])+1e-3;S[y:y+ch,x:x+cw]+=q*w;W[y:y+ch,x:x+cw]+=w
D=.45*G+.55*S/W;g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
import cv2.ximgproc as xp
D=xp.guidedFilter(im.astype(np.float32)/255,D.astype(np.float32),10,2e-4)
cv2.imwrite('g0.jpg',cv2.resize(np.clip(G*255,0,255).astype(np.uint8),(1600,900)));np.save('gleb.npy',D.astype(np.float32));cv2.imwrite('gleb.jpg',cv2.resize(np.clip(D*255,0,255).astype(np.uint8),(1600,900)))
