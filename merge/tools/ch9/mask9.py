import numpy as np, cv2
from scipy import ndimage
PAIRS=((0,1),(1,2),(0,2))
def mask9(ps,thr=45,sm=7):
    A=[p.astype(int) for p in ps]
    d=np.maximum.reduce([np.abs(A[i]-A[j]).max(2) for i,j in PAIRS]).astype(float)
    d=ndimage.uniform_filter(d,sm)
    m=d>thr; m=ndimage.binary_opening(m,iterations=2)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1))
    m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.04])
    m=ndimage.binary_closing(m,iterations=6); m=ndimage.binary_fill_holes(m)
    m=ndimage.binary_opening(m,iterations=4)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1))
    return np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.04])
def refine(p,M,thr=100,tol=14):
    p8=p.astype(np.uint8); p=p.astype(float); dark=p.mean(2)<thr
    m=M.copy()
    for _ in range(3): m=m|(ndimage.binary_dilation(m)&dark)
    m=ndimage.binary_fill_holes(m)
    bgimg=cv2.inpaint(p8,(ndimage.binary_dilation(m,iterations=3)*255).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(float)
    same=(np.abs(p-bgimg).max(2)<tol)&m&~dark
    same=ndimage.binary_opening(same,iterations=2)
    # 바깥과 이어진 배경색 덩어리만 지움
    lab,n=ndimage.label(same); ring=ndimage.binary_dilation(~m,iterations=1)
    kill=set(np.unique(lab[ring&same]))-{0}
    m=m&~np.isin(lab,list(kill))
    m=ndimage.binary_opening(m,iterations=1)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.03])
    return ndimage.binary_fill_holes(m)
def outside_of(p,thr=100):
    bar=ndimage.binary_dilation(p.astype(float).mean(2)<thr,iterations=1)
    lab,n=ndimage.label(~bar); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    return np.isin(lab,list(edge)),bar
def grow_up(p,M,thr=100):
    out,bar=outside_of(p,thr); encl=~out&~bar
    H,W=M.shape; top=np.full(W,H)
    for x in range(W):
        ys=np.where(M[:,x])[0]
        if len(ys): top[x]=ys[0]
    from scipy.ndimage import minimum_filter1d
    top=minimum_filter1d(top,81)
    lab,n=ndimage.label(encl); m=M.copy()
    objs=ndimage.find_objects(lab)
    for _ in range(12):
        near=ndimage.binary_dilation(m,iterations=3); add=False
        ids=set(np.unique(lab[near&encl&~m]))-{0}
        for j in ids:
            sl=objs[j-1]; cm=lab[sl]==j
            ys,xs=np.where(cm); ys=ys+sl[0].start; xs=xs+sl[1].start
            if (ys>top[xs]+15).mean()>.2: continue
            if cm.sum()>H*W*.08: continue
            m[ys,xs]=True; add=True
        if not add: break
    return m
def full9(p,M,thr=100,tol=16):
    m=grow_up(p,M,thr)
    dark=p.astype(float).mean(2)<thr
    for _ in range(3): m=m|(ndimage.binary_dilation(m)&dark)
    m=ndimage.binary_fill_holes(m)
    # 다른 단계 그림 때문에 들어온 배경(하늘·바닥) 덩어리 빼기: 바깥과 이어진 + 배경색
    out,bar=outside_of(p,thr)
    p8=p.astype(np.uint8)
    bgimg=cv2.inpaint(p8,(ndimage.binary_dilation(m,iterations=3)*255).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(float)
    leak=m&out&(np.abs(p.astype(float)-bgimg).max(2)<tol)
    lab,n=ndimage.label(leak); sz=ndimage.sum(leak,lab,range(1,n+1))
    m=m&~np.isin(lab,[j+1 for j in range(n) if sz[j]>40])
    m=ndimage.binary_opening(m,iterations=1)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.03])
    return ndimage.binary_fill_holes(m)
def gc9(p,M,up=.45,side=.04,it=6):
    H,W=M.shape; ys,xs=np.where(M); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    h=y1-y0; w=x1-x0
    Y0=max(0,int(y0-h*up)); X0=max(0,int(x0-w*side)); X1=min(W-1,int(x1+w*side)); Y1=min(H-1,int(y1+h*.04))
    gm=np.full((H,W),cv2.GC_BGD,np.uint8)
    gm[Y0:Y1+1,X0:X1+1]=cv2.GC_PR_BGD
    gm[M]=cv2.GC_PR_FGD
    gm[ndimage.binary_erosion(M,iterations=8)]=cv2.GC_FGD
    bgd=np.zeros((1,65),np.float64); fgd=np.zeros((1,65),np.float64)
    cv2.grabCut(np.ascontiguousarray(p.astype(np.uint8)[...,::-1]),gm,None,bgd,fgd,it,cv2.GC_INIT_WITH_MASK)
    m=(gm==cv2.GC_FGD)|(gm==cv2.GC_PR_FGD)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.03])
    m=ndimage.binary_fill_holes(m)
    dark=p.astype(float).mean(2)<120
    for _ in range(2): m=m|(ndimage.binary_dilation(m)&dark)
    return ndimage.binary_opening(m,iterations=1)
def cut9(p,M,clip=(),padf=.015):
    f=full9(p,M); g=gc9(p,f)
    H,W=f.shape
    for a,b,c,d in clip: f[int(b*H):int(d*H),int(a*W):int(c*W)]=False; g[int(b*H):int(d*H),int(a*W):int(c*W)]=False
    ys,xs=np.where(f); x0,x1=xs.min(),xs.max(); pad=int((x1-x0)*padf)
    g[:,:max(0,x0-pad)]=False; g[:,x1+pad+1:]=False
    g=ndimage.binary_opening(g,iterations=3)
    lab,n=ndimage.label(g); sz=ndimage.sum(g,lab,range(1,n+1)); g=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.03])
    top=np.full(W,H)
    for x in range(W):
        c=np.where(g[:,x])[0]
        if len(c): top[x]=c[0]
    yy=np.arange(H)[:,None]
    g=g|(f&(yy<top[None,:]))
    dark=p.astype(float).mean(2)<120
    g=g|(ndimage.binary_dilation(g,iterations=2)&dark)
    return ndimage.binary_fill_holes(g)
CLIP9={'footbath':[(0,.35,.283,1),(.795,.35,1,1)],'egg':{0:[(.767,.57,1,.75),(.81,.75,1,1),(.47,0,.65,.255)],1:[(.772,.57,1,1),(.47,0,.65,.255)],2:[(.772,.57,1,1),(.47,0,.65,.255)]},'yuzu':[(.81,.3,1,.7),(0,.3,.245,.7)]}
def clip9(k,i):
    c=CLIP9.get(k,())
    return c.get(i,()) if isinstance(c,dict) else c
