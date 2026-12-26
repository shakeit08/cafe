# 솜이 한복 6번(생각): 원래 자리에 있는 반대편 눈의 크기만 키움 (다른 곳은 그대로)
import cv2,numpy as np,sys
D='/home/claude/work/seol/got/';O=cv2.imread(D+'walk_rabbit_hanbok.png',cv2.IMREAD_UNCHANGED);N=cv2.imread(D+'walk_rabbit_hanbok_noeye.png',cv2.IMREAD_UNCHANGED)
def make(k,dx=0,dy=0):
    cx,cy=1332,687;R=16;r=O[cy-R:cy+R,cx-R:cx+R,:3].astype(np.float32);g=r.mean(2);n,lab=cv2.connectedComponents((g<150).astype(np.uint8),connectivity=4)
    m=(lab==lab[R,R]).astype(np.uint8);ys,xs=np.where(m);mx,my=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;col=np.median(r[m>0],0);print('원래',np.ptp(xs)+1,np.ptp(ys)+1)
    Z=8;W=64;M=np.float32([[k*Z,0,(W/2+dx)*Z-mx*k*Z],[0,k*Z,(W/2+dy)*Z-my*k*Z]]);b=cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32),(0,0),.9),M,(W*Z,W*Z),flags=cv2.INTER_CUBIC)
    a=cv2.resize((b>.5).astype(np.float32),(W,W),interpolation=cv2.INTER_AREA);a=cv2.GaussianBlur(a,(0,0),.55)[...,None]
    o=N.copy();x0=int(round(cx-R+mx))-W//2;y0=int(round(cy-R+my))-W//2;t=o[y0:y0+W,x0:x0+W,:3];t[:]=np.clip(t*(1-a)+col*a+.5,0,255);return o
if __name__=='__main__':
    cv2.imwrite(D+'walk_rabbit_hanbok_fix.png',make(1.4,0,-2))
