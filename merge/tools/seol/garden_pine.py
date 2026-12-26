# 받은 그림에서 소나무 두 그루만 떼어 꾸미기 전/꾸민 배경에 똑같이 넣기
import cv2,numpy as np
D='/home/claude/work/seol/';W,H=2304,1728;k=W/1448
p=cv2.resize(cv2.imread(D+'got/garden_pine.png'),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
ref=cv2.imread(D+'got/garden_earth_base2.png').astype(np.float32)
d=cv2.GaussianBlur(np.abs(p-ref),(0,0),1).max(2);m=np.zeros((H,W),np.uint8)
for x0,x1 in((0,345),(1115,1448)):
    s=np.s_[int(262*k):int(449*k),int(x0*k):int(x1*k)];m[s]=(d[s]>26)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m);keep=[i for i in range(1,n) if st[i,4]>1500];print([st[i].tolist() for i in keep])
m=np.isin(lab,keep).astype(np.uint8)*255
a=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1).astype(np.float32)[...,None]/255
wall=np.zeros((H,W,1),np.float32);wall[:int(448.5*k)]=1;a*=wall
for i in(1,2):
    b=cv2.imread(D+f'got/garden_earth_base{i}.png').astype(np.float32);cv2.imwrite(D+f'cut/garden_base{i}.png',np.clip(b*(1-a)+p*a+.5,0,255).astype(np.uint8))
