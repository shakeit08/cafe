# 해마 정면 얼굴: 옆에 튀어나온 주둥이를 떼어 얼굴 가운데(입 자리)에 붙이고, 뗀 자리는 머리 테두리를 이어 그림
import sys, numpy as np
from PIL import Image
from scipy import ndimage
def fitcircle(xs,ys):
    A=np.c_[2*xs,2*ys,np.ones(len(xs))]; b=xs**2+ys**2
    cx,cy,c=np.linalg.lstsq(A,b,rcond=None)[0]; return cx,cy,np.sqrt(c+cx**2+cy**2)
def run(src,dst,eyes_mid_x,mouth_y):
    im=Image.open(src).convert('RGBA'); a=np.array(im).astype(float)
    rgb=a[...,:3]; al=a[...,3]
    dark=(rgb.sum(-1)<330)&(al>200)
    # 1) 주둥이 원: x>918, y 280~370 의 진한 테두리 바깥쪽 가장자리
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
    reg=(xx>918)&(xx<990)&(yy>275)&(yy<375)
    ys,xs=np.where(dark&reg)
    # 바깥 가장자리 = 각 행에서 가장 오른쪽 진한 픽셀
    pts=[]
    for y in np.unique(ys):
        x=xs[ys==y].max(); pts.append((x,y))
    for x in np.unique(xs):
        yv=ys[xs==x]; pts+= [(x,yv.min()),(x,yv.max())]
    P=np.array(pts,float); keep=P[:,0]>945
    xm=xs.max(); c=xs>xm-20; ytop=ys[c].min(); ybot=ys[c].max()
    sro=(ybot-ytop)/2+0.5; scy=(ybot+ytop)/2; scx=xm-sro+1
    # 2) 머리 테두리 원: 주둥이 위·아래의 머리 테두리 바깥 가장자리
    hp=[]
    for y in list(range(170,290))+list(range(362,395)):
        row=np.where(dark[y,820:1000])[0]
        if len(row): hp.append((820+row.max(),y))
    H=np.array(hp,float); hcx,hcy,hro=fitcircle(H[:,0],H[:,1])
    # 테두리 두께
    th=[]
    for y in range(240,290):
        row=np.where(dark[y,860:935])[0]
        if len(row): 
            r=860+row; seg=r[r>r.max()-25]; th.append(seg.max()-seg.min()+1)
    t=float(np.median(th)); hri=hro-t
    col=np.median(rgb[dark&(yy>240)&(yy<290)&(xx>860)&(xx<935)],0)
    print('snout',round(scx,1),round(scy,1),round(sro,1),'head',round(hcx,1),round(hcy,1),round(hro,1),'t',t)
    # 3) 주둥이 스프라이트: 오른쪽 반을 떼어 좌우 대칭으로 만들고 콧구멍을 가운데에
    R=int(np.ceil(sro))+2; x0,y0=int(round(scx))-R,int(round(scy))-R
    patch=a[y0:y0+2*R+1,x0:x0+2*R+1].copy()
    py,px=np.mgrid[0:2*R+1,0:2*R+1]; dx=px-(scx-x0); dy=py-(scy-y0); d=np.hypot(dx,dy)
    mirror=patch[:,::-1].copy()
    left=px<(scx-x0)
    sp=patch.copy(); sp[left]=mirror[left]
    # 콧구멍(원래 주둥이 안의 작은 진한 덩어리)
    inner=d<sro-t-1
    pdark=(patch[...,:3].sum(-1)<330)&inner
    lab,n=ndimage.label(pdark)
    if n:
        sz=ndimage.sum(pdark,lab,range(1,n+1)); m=lab==np.argmax(sz)+1
        my,mx=np.where(m); nh=(my.max()-my.min()+5, mx.max()-mx.min()+5)
        ny0,nx0=my.min()-2,mx.min()-2; nost=patch[ny0:ny0+nh[0],nx0:nx0+nh[1]].copy()
        # 안쪽을 먼저 노란색으로 채우고 콧구멍을 정가운데에
        fill=np.median(patch[inner&~pdark][:, :3],0)
        sp[inner,:3]=fill; sp[inner,3]=255
        cy0=int(round((scy-y0)-nh[0]/2)); cx0=int(round((scx-x0)-nh[1]/2))
        sub=sp[cy0:cy0+nh[0],cx0:cx0+nh[1]]
        nm=ndimage.binary_dilation(m[ny0:ny0+nh[0],nx0:nx0+nh[1]],iterations=1)
        w=(nost[...,:3].sum(-1)<600)  # 테두리 부드러운 부분 포함
        sub[w]=nost[w]
    # 원 밖은 투명, 테두리 바깥 가장자리 부드럽게
    edge=np.clip(sro+0.5-d,0,1); sp[...,3]=np.minimum(sp[...,3],edge*255)
    # 4) 머리에서 주둥이 지우기
    out=a.copy()
    face=np.median(rgb[(yy>300)&(yy<350)&(xx>860)&(xx<895)&~dark&(rgb.sum(-1)>600)&(np.abs(rgb[...,0]-rgb[...,2])>40)],0)
    ya=int(scy-sro)-2; yb=int(scy+sro)+2
    def outer(y):
        row=np.where(dark[y,820:1000])[0]
        return 820+row.max() if len(row) else None
    fy=[y for y in list(range(ya-70,ya-28))+list(range(yb+14,yb+26)) if outer(y) is not None]
    fx=[outer(y)+1 for y in fy]
    cf=np.polyfit(fy,fx,2)
    for y in range(ya-28,yb+14):
        xo=np.polyval(cf,y)
        for x in range(860,int(scx+sro+12)):
            px=out[y,x]
            if x>xo+0.5: out[y,x,3]=0; continue
            if x>xo-t-0.5:
                a_o=np.clip(xo-x+0.5,0,1); a_i=np.clip(x-(xo-t)+0.5,0,1)
                base=px[:3] if px[:3].sum()>=500 else face
                out[y,x,:3]=base*(1-a_i)+col*a_i; out[y,x,3]=255*a_o
            elif x>xo-t-10 and px[:3].sum()<500:
                out[y,x,:3]=face; out[y,x,3]=255
    # 5) 가운데에 붙이기
    O=Image.fromarray(np.clip(out,0,255).astype(np.uint8),'RGBA')
    S=Image.fromarray(np.clip(sp,0,255).astype(np.uint8),'RGBA')
    O.alpha_composite(S,(int(round(eyes_mid_x-(scx-x0))),int(round(mouth_y-(scy-y0)))))
    O.save(dst)
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]))
