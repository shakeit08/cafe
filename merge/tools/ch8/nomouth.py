# 해마 얼굴의 입 지우기: 상자 안에서 가운데에 가장 가까운 진한 선 덩어리(입)를 찾아 채워진 모양으로 만들고 주변 색으로 메움
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage
def erase(path_in, path_out, boxes, preview=None):
    im=Image.open(path_in).convert('RGBA'); a=np.array(im); rgb=a[...,:3].copy()
    full=np.zeros(a.shape[:2],bool)
    for (x0,y0,x1,y1) in boxes:
        r=rgb[y0:y1,x0:x1].astype(int)
        dark=(r.sum(-1)<330)
        lab,n=ndimage.label(dark)
        cy,cx=(y1-y0)/2,(x1-x0)/2; best=None
        for i in range(1,n+1):
            ys,xs=np.where(lab==i)
            if len(ys)<15: continue
            d=np.hypot(ys.mean()-cy,xs.mean()-cx)
            if best is None or d<best[0]: best=(d,i)
        m=lab==best[1]
        m=ndimage.binary_fill_holes(ndimage.binary_closing(m,iterations=3))
        m=ndimage.binary_dilation(m,iterations=3)
        full[y0:y1,x0:x1]|=m
    bgr=cv2.cvtColor(rgb,cv2.COLOR_RGB2BGR)
    out=cv2.inpaint(bgr,full.astype(np.uint8)*255,7,cv2.INPAINT_TELEA)
    a[...,:3]=cv2.cvtColor(out,cv2.COLOR_BGR2RGB)
    Image.fromarray(a,'RGBA').save(path_out)
    if preview:
        tiles=[]
        for (x0,y0,x1,y1) in boxes:
            p=20; c=(max(0,x0-p),max(0,y0-p),x1+p,y1+p)
            t1=im.crop(c).convert('RGB'); t2=Image.fromarray(a,'RGBA').crop(c).convert('RGB')
            t=Image.new('RGB',(t1.width*2+4,t1.height),'white'); t.paste(t1,(0,0)); t.paste(t2,(t1.width+4,0))
            tiles.append(t.resize((t.width*3,t.height*3),Image.NEAREST))
        W=max(t.width for t in tiles); H=sum(t.height+6 for t in tiles); c=Image.new('RGB',(W,H),'gray'); y=0
        for t in tiles: c.paste(t,(0,y)); y+=t.height+6
        c.save(preview)
