# 솜이 한복 5번(인사): 반대편 웃는 눈의 선을 앞쪽 눈에 가깝게 굵게 (안쪽 자리는 그대로, 바깥쪽으로만)
import cv2,numpy as np
D='/home/claude/work/seol/got/';im=cv2.imread(D+'walk_rabbit_hanbok2.png',cv2.IMREAD_UNCHANGED)
X,Y,K=1017,1303,1380/244;H=202;W=244;Z=8
P=np.array([(907,333),(905,295),(918,258),(950,236),(992,230),(1040,252)],float)/K
from numpy import linspace
def smooth(p,n=40):
    q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(q)-2):
        for t in linspace(0,1,n,endpoint=False):
            a,b,c,d=q[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-1]])
m=np.zeros((H*Z,W*Z),np.uint8);R=int(round(43/K*Z))
for x,y in smooth(P): cv2.circle(m,(int(x*Z),int(y*Z)),R,255,-1)
a=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.35)[...,None]
t=im[Y:Y+H,X:X+W,:3];q=t[int(330/K):int(640/K),int(70/K):int(520/K)].reshape(-1,3);col=np.median(q[q.mean(1)<75],0);print(col)
t[:]=np.clip(t*(1-a)+col*a+.5,0,255);cv2.imwrite(D+'walk_rabbit_hanbok2_fix.png',im)
