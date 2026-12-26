# 새 배경의 돌바닥을 연한 흙 마당으로 (꾸미기 전/꾸민 판 둘 다 2304×1728)
import cv2,numpy as np
D='/home/claude/work/seol/got/';W,H=2304,1728
EARTH=np.array((170,206,241),np.float32)   # BGR
def go(src,dst):
    im=cv2.resize(cv2.imread(D+src),(W,H),interpolation=cv2.INTER_LANCZOS4) if cv2.imread(D+src).shape[1]!=W else cv2.imread(D+src)
    f=im.astype(np.float32);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    row=g[:,1040:1260].mean(1)
    top=950+int(np.argmin(row[950-30:1010]))-30;bot=1500+int(np.argmin(row[1500:1550]))   # 담 아래 선, 돌길 윗선
    if dst.endswith('base2.png'): top=int(np.max(np.where(row[930:1000]<row[1010]-14)[0]))+930
    base=np.median(f[1100:1400,900:1400].reshape(-1,3),0);print(src,'floor',top,bot,base)
    m=(np.abs(f-base).max(2)<30).astype(np.uint8);m[:top+3]=0;m[bot-3:]=0
    n,lab=cv2.connectedComponents(m);m=(lab==lab[1300,1150]).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));m[:top+2]=0;m[bot-2:]=0
    dv=cv2.GaussianBlur((f-base).mean(2),(0,0),1.2);sh=np.where(dv<-13,(dv+13)/base.mean(),0)   # 옅은 돌 무늬는 지우고 그림자만 남김
    new=EARTH*(1+sh[...,None]);a=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1).astype(np.float32)[...,None]/255
    out=f*(1-a)+new*a;cv2.imwrite(D+dst,np.clip(out+.5,0,255).astype(np.uint8))
go('garden_bg_A.png','garden_earth_base1.png');go('garden_bg2_line.png','garden_earth_base2.png')
