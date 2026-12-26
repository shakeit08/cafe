# 떡국 그림: 나무늘보 머리 위에 잘못 뜬 김 지우기 (왼쪽 창살 한 칸을 옮겨 덮음)
import cv2,numpy as np
D='/home/claude/work/seol/got/';im=cv2.imread(D+'story_tteokguk.png')[...,:3];X,Y=1220,140;Z=8
r=im[Y:Y+120,X:X+180].copy();b=cv2.resize(r,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC);H,W=b.shape[:2]
src=cv2.warpAffine(b,np.float32([[1,0,146],[0,1,-15]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
s2=cv2.warpAffine(b,np.float32([[1,0,-100],[0,1,10]]),(W,H),borderMode=cv2.BORDER_REPLICATE);src[:,626:]=s2[:,626:]   # 오른쪽 끝은 오른쪽 창살에서
hair=lambda a:cv2.dilate((cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)<78).astype(np.uint8),np.ones((9,9),np.uint8))
low=np.zeros((H,W),np.uint8);low[500:]=1
m=np.zeros((H,W),np.uint8);m[205:575,490:676]=1;m[(hair(b)&low)>0]=0
bad=((hair(src)&low)>0)&(m>0);b2=np.where((m>0)[...,None]&~bad[...,None],src,b)
b2=cv2.inpaint(b2,bad.astype(np.uint8),9,cv2.INPAINT_TELEA)
a=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None]*m[...,None]
o=cv2.resize((b*(1-a)+b2*a),(180,120),interpolation=cv2.INTER_AREA);ch=cv2.resize(m,(180,120),interpolation=cv2.INTER_AREA)>0
r[ch]=np.clip(o[ch]+.5,0,255);im[Y:Y+120,X:X+180]=r;cv2.imwrite(D+'story_tteokguk_fix.png',im)
