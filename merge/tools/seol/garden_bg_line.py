# 한옥 마당(꾸민 판) 앞 화단 두 곳의 선을 소품만큼 굵게
import cv2,numpy as np
D='/home/claude/work/seol/'
im=cv2.imread(D+'got/garden_bg2_clean.png');H,W=im.shape[:2];Z=2
OUT,IN,MID=3,2,2          # 바깥선 밖/안으로, 안쪽 선 굵힘(2304폭 기준 px)
BR=(50,58,91)             # #5b3a32 BGR
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def aa(mask,shape):       # 부드러운 가장자리
    m=cv2.GaussianBlur(mask,(0,0),2.2);m=np.clip((m.astype(np.float32)-96)/64,0,1)
    return cv2.resize(m,shape,interpolation=cv2.INTER_AREA)
def go(x0,x1,y0,y1,edge):
    r=im[y0:y1,x0:x1];h,w=r.shape[:2]
    R=cv2.resize(r,(w*Z,h*Z),interpolation=cv2.INTER_CUBIC)
    lum=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY);sat=R[:,:,2].astype(int)-R[:,:,0]
    dark=((lum<128)&(sat>15)).astype(np.uint8)*255
    dark=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,el(3))
    P=cv2.copyMakeBorder(dark,2,2,2,2,cv2.BORDER_CONSTANT,value=0)
    if edge=='L': P[:, :2]=255
    else: P[:, -2:]=255
    f=P.copy();cv2.floodFill(f,None,(w*Z//2,2),128);out=(f==128).astype(np.uint8)*255
    cv2.floodFill(f,None,(w*Z//2,h*Z),128);out=(f==128).astype(np.uint8)*255
    fg=255-out[2:-2,2:-2]
    n,lab,st,_=cv2.connectedComponentsWithStats(fg);fg=(lab==1+st[1:,4].argmax()).astype(np.uint8)*255
    fg0=fg;fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,el(13))
    xa,xb=(270,340) if edge=='L' else (w-340,w-270)      # 덤불과 등 사이 틈은 덤불색으로
    gap=np.zeros_like(fg);gap[70*Z:150*Z,xa*Z:xb*Z]=cv2.subtract(fg,fg0)[70*Z:150*Z,xa*Z:xb*Z]
    g=aa(cv2.dilate(gap,el(5)),(w,h))[...,None];r=(r*(1-g)+np.array((112,184,166),np.float32)*g)
    pad=40;F=cv2.copyMakeBorder(fg,pad,pad,pad,pad,cv2.BORDER_REPLICATE)
    big=cv2.dilate(F,el(OUT*Z));small=cv2.erode(F,el((IN+4)*Z));c=lambda a:a[pad:-pad,pad:-pad]
    ring=c(cv2.subtract(big,small))
    # 안쪽은 덤불과 돌의 경계선만 굵게(등·꽃·잎은 원래 선 그대로)
    zone=np.zeros_like(fg);xa,xb=(40,322) if edge=='L' else (w-322,w-40)
    zone[212*Z:240*Z,xa*Z:xb*Z]=255
    inner=cv2.bitwise_and(cv2.dilate(cv2.bitwise_and(dark,zone),el(MID*Z)),fg)
    for mk in (inner,ring):
        a=aa(mk,(w,h))[...,None];r=(r*(1-a)+np.array(BR,np.float32)*a)
    im[y0:y1,x0:x1]=np.clip(r+.5,0,255).astype(np.uint8)
go(0,520,1240,1545,'L');go(W-520,W,1240,1545,'R')
cv2.imwrite(D+'got/garden_bg2_line.png',im)
