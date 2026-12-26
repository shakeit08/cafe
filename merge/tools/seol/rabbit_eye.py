# 솜이 한복 시트: 코 옆에 점으로 찍힌 반대편 눈 두 곳 지우기
import cv2,numpy as np
D='/home/claude/work/seol/got/';im=cv2.imread(D+'walk_rabbit_hanbok.png',cv2.IMREAD_UNCHANGED);out=im.copy()
for cx,cy in((854,701),(1332,687)):
    y0,x0=cy-22,cx-22;r=im[y0:y0+44,x0:x0+44];g=cv2.cvtColor(r[...,:3],cv2.COLOR_BGR2GRAY)
    dk=(g<150).astype(np.uint8);n,lab=cv2.connectedComponents(dk,connectivity=4);k=lab[22,22];dot=(lab==k).astype(np.uint8);print(cx,k,dot.sum(),[int(v) for v in(np.where(dot)[1].min(),np.where(dot)[1].max())])
    m=cv2.dilate(dot,np.ones((3,3),np.uint8),iterations=3);oth=cv2.dilate(((dk>0)&(lab!=k)).astype(np.uint8),np.ones((3,3),np.uint8),iterations=1);m[oth>0]=0
    skin=np.median(r[(g>215)][:,:3],0);a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)[...,None];a=np.maximum(a,m[...,None])
    a[oth>0]=0;out[y0:y0+44,x0:x0+44,:3]=np.clip(r[...,:3]*(1-a)+skin*a+.5,0,255)
cv2.imwrite(D+'walk_rabbit_hanbok_noeye.png',out)
