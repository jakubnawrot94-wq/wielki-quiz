"""Maska ruchu „Rohan” (z maski_reczne.py), w układzie 1600×900 źródła."""
import cv2,numpy as np,pathlib
def maska(f):
    im=cv2.imread(str(pathlib.Path(__file__).resolve().parent/'zrodla/rohan.webp'));h,w=im.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32);b=im[...,0].astype(np.float32);r=im[...,2].astype(np.float32)
    def elipsa(x,y,rx,ry):m=np.zeros((h,w),np.float32);cv2.ellipse(m,(x,y),(rx,ry),0,0,360,1.0,-1);return m
    sky=((Y<300)&(b>r*.93)&(b>150)).astype(np.float32);sky*=((Y<150)|((Y<250)&((X>880)&(X<1100)))|((Y<170)&(X>1500))).astype(np.float32);sky[:,70:260]=0;sky=cv2.GaussianBlur(cv2.erode(sky,np.ones((15,15))),(0,0),10)
    R=np.clip((Y-590)/420,0,1)**1.2*.72;kam=np.zeros((h,w),np.float32)
    for x,y,rx,ry in((200,920,215,115),(510,975,90,50),(1735,1060,210,110),(470,1115,95,35),(1130,632,45,14),(1425,622,35,10)):kam=np.maximum(kam,elipsa(x,y,rx,ry))
    R*=1-cv2.GaussianBlur(kam,(0,0),9);ban=np.zeros((h,w),np.float32);cv2.fillPoly(ban,[np.array([(98,185),(242,200),(222,680),(86,668)])],1.0);ban*=(X>93);ban=cv2.GaussianBlur(ban,(0,0),5);R=np.maximum(R*(1-ban),ban*(.10+.55*np.clip((Y-200)/470,0,1)));R*=1-((X>55)&(X<94)&(Y>110)&(Y<870))
    return f(cv2.GaussianBlur(R,(0,0),4)),f(0*R),f(sky)
