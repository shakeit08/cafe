# 이야기 그림(나노바나나 수정본)의 제미나이 표시를 수정 전 그림의 같은 자리로 덮어 지움
import sys,cv2,numpy as np
fix,src,out=sys.argv[1:4];boxes=[tuple(map(int,b.split(','))) for b in sys.argv[4:]]   # x0,y0,x1,y1 (수정본 기준)
f=cv2.imread(fix)[...,:3];s=cv2.resize(cv2.imread(src)[...,:3],(f.shape[1],f.shape[0]),interpolation=cv2.INTER_CUBIC)
for x0,y0,x1,y1 in boxes:
    P=40;F=f[y0-P:y1+P,x0-P:x1+P].astype(np.float32);S=s[y0-P:y1+P,x0-P:x1+P].astype(np.float32);m=np.zeros(F.shape[:2],np.float32);m[P:-P,P:-P]=1
    # 자리 어긋남 맞추기(표시 바깥 테두리 기준)
    best=None;w=(1-m)[8:-8,8:-8,None]
    for dy in range(-6,7):
        for dx in range(-6,7):
            e=(np.abs(np.roll(S,(dy,dx),(0,1))-F)[8:-8,8:-8]*w).mean()
            if best is None or e<best[0]: best=(e,dy,dx)
    S=np.roll(S,best[1:],(0,1));off=np.median((F-S)[m==0],0);print('맞춤',best,off)
    a=cv2.GaussianBlur(m,(0,0),5)[...,None];a=np.where(m[...,None]>0,np.clip(a*2-.0,0,1),0);f[y0-P:y1+P,x0-P:x1+P]=np.clip(F*(1-a)+(S+off)*a+.5,0,255)
cv2.imwrite(out,f)
