"""Choragiew z pelikanem (wlasny, uproszczony rysunek wedlug herbu Grabowa nad Prosna): herb.py <plik.png>"""
import sys,numpy as np,cv2
W,H=720,980;S=2
def kr(P,n=24):
    P=np.array(P,float);o=[];N=len(P)
    for i in range(N):
        a,b,c,d=P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def wyp(im,P,c,gl=True):cv2.fillPoly(im,[np.round((kr(P) if gl else np.array(P,float))*S*8).astype(np.int32)],c,cv2.LINE_AA,3)
def lin(im,P,c,w):
    P=np.array(P,float);o=[]
    for i in range(len(P)-1):
        a,b,e,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,16,endpoint=False):o.append(.5*((2*b)+(-a+e)*t+(2*a-5*b+4*e-d)*t*t+(-a+3*b-3*e+d)*t**3))
    o.append(P[-1]);cv2.polylines(im,[np.round(np.array(o)*S*8).astype(np.int32)],False,c,int(w*S),cv2.LINE_AA,3)
def rysuj():
    R=(36,30,196);B=(246,248,250);C=(70,60,60);Z=(74,132,58);ZC=(40,84,30);im=np.zeros((H*S,W*S,3),np.uint8);im[:]=R
    cv2.rectangle(im,(26*S,26*S),((W-26)*S,(H-26)*S),(70,190,226),5*S,cv2.LINE_AA)
    # skrzydlo tylne i przednie: piora od nasady
    def skrz(x0,y0,kat,dl,n,sz):
        for i in range(n):
            t=i/(n-1);a=np.radians(kat[0]+(kat[1]-kat[0])*t);L=dl*(1-.52*t**1.2);dx,dy=np.cos(a),-np.sin(a);nx,ny=-dy,dx;bx,by=x0+26*t*1.6,y0+70*t
            wyp(im,[(bx-nx*sz*.5,by-ny*sz*.5),(bx+dx*L*.5-nx*sz,by+dy*L*.5-ny*sz),(bx+dx*L*.9-nx*sz*.5,by+dy*L*.9-ny*sz*.5),(bx+dx*L,by+dy*L),(bx+dx*L*.85+nx*sz*.7,by+dy*L*.85+ny*sz*.7),(bx+dx*L*.4+nx*sz,by+dy*L*.4+ny*sz)],B);lin(im,[(bx+dx*L*.18,by+dy*L*.18),(bx+dx*L*.6,by+dy*L*.6),(bx+dx*L*.97,by+dy*L*.97)],(176,182,196),2)
    skrz(372,410,(72,44),300,6,20);skrz(402,436,(52,4),330,10,22)
    # ogon, tulow, szyja, glowa
    for k in range(5):wyp(im,[(480,620+k*9),(600,650+k*16),(664-k*8,676+k*20),(590,690+k*16),(470,670+k*8)],B);lin(im,[(500,640+k*9),(600,668+k*16),(650-k*8,680+k*20)],(176,182,196),2)
    wyp(im,[(300,470),(352,420),(430,440),(500,540),(540,640),(490,700),(400,712),(330,670),(292,580)],B)
    lin(im,[(332,520),(368,440),(372,350),(330,282),(262,276),(220,330),(222,392),(254,436)],B,58);wyp(im,[(212,400),(232,374),(278,388),(300,430),(282,466),(240,462)],B)
    wyp(im,[(262,452),(298,424),(330,500),(342,566),(300,520)],(88,178,236));lin(im,[(284,446),(312,500),(340,560)],C,2.5);cv2.circle(im,(252*S,418*S),6*S,C,-1,cv2.LINE_AA)
    for x,y in((322,596),(346,626),(318,648)):wyp(im,[(x,y-16),(x+8,y+4),(x,y+12),(x-8,y+4)],(40,30,168))
    for x in(400,448):lin(im,[(x,700),(x+14,742),(x-14,800)],(96,170,228),11)
    # piskleta
    for x,y,s in((168,742,1),(236,728,1.08),(304,748,.95)):
        wyp(im,[(x-26*s,y+70*s),(x-24*s,y+20*s),(x-8*s,y-6*s),(x+14*s,y+4*s),(x+28*s,y+36*s),(x+22*s,y+74*s)],B);lin(im,[(x,y+8*s),(x+3*s,y-22*s)],B,20*s);cv2.circle(im,(int((x+6*s)*S),int((y-30*s)*S)),int(15*s*S),B,-1,cv2.LINE_AA);wyp(im,[(x+14*s,y-40*s),(x+34*s,y-56*s),(x+20*s,y-28*s)],(88,178,236),False);cv2.circle(im,(int((x+9*s)*S),int((y-33*s)*S)),int(3*S),C,-1,cv2.LINE_AA)
        wyp(im,[(x-24*s,y+28*s),(x-58*s,y+4*s),(x-50*s,y+34*s),(x-20*s,y+54*s)],B)
    # gniazdo
    wyp(im,[(96,800),(200,786),(360,796),(520,786),(612,800),(588,880),(470,922),(350,930),(230,920),(120,878)],Z);rs=np.random.RandomState(4)
    for j in range(5):
        for i in range(11):
            x=122+i*46+(j%2)*22;y=808+j*24
            if x>590-j*18 or x<112+j*18:continue
            for q in(-6,1,8):lin(im,[(x-20,y+q+(5 if (i+j)%2 else -5)),(x,y+q),(x+20,y+q-(5 if (i+j)%2 else -5))],ZC if q<8 else (110,168,92),3)
    return cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
if __name__=='__main__':cv2.imwrite(sys.argv[1],rysuj())
