# 설맞이 재료·생산기 시트 자르기 → cut/<계열>-N.webp, <계열>-gen[2|3].webp (무손실)
import numpy as np, cv2, sys
from PIL import Image
G='/home/claude/work/seol/got/'; O='/home/claude/work/seol/cut/'
def parts(path, erase=None, dil=0.012):
    a=np.array(Image.open(path).convert('RGBA')); H,W=a.shape[:2]
    if erase: x0,y0,x1,y1=erase; a[H+y0:H+y1,W+x0:W+x1,3]=0
    m=(a[...,3]>24).astype(np.uint8); k=max(3,int(W*dil))|1
    n,lab,st,cen=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((k,k),np.uint8)))
    out=[]
    for i in range(1,n):
        if st[i,4] < W*H*0.004: continue
        sel=(lab==i)&(m>0); ys,xs=np.where(sel); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        c=a[y0:y1,x0:x1].copy(); c[...,3]=np.where(sel[y0:y1,x0:x1],c[...,3],0)
        out.append(((y0+y1)/2/H,(x0+x1)/2/W,Image.fromarray(c)))
    rows=sorted(out,key=lambda t:(t[0]>0.5,t[1])); return [t[2] for t in rows]
def save(im,name):
    p=max(4,round(max(im.size)*0.02)); c=Image.new('RGBA',(im.width+2*p,im.height+2*p),(0,0,0,0)); c.paste(im,(p,p)); c.save(O+name+'.webp','WEBP',lossless=True,quality=100,method=6)
for ch,f,n,er in [('seolTteok','items_tteok.png',7,None),('seolHangwa','items_hangwa.png',6,(-175,-175,-50,-50)),('seolSikhye','items_sikhye.png',5,(-190,-190,-40,-40))]:
    P=parts(G+f,er); assert len(P)==n+1,(ch,len(P))
    for i,im in enumerate(P[:n]): save(im,f'{ch}-{i+1}')
    save(P[n],f'{ch}-gen'); print(ch,[im.size for im in P])
P=parts(G+'gens_lv23.png'); assert len(P)==6,len(P)
for j,ch in enumerate(['seolTteok','seolHangwa','seolSikhye']): save(P[j],f'{ch}-gen2'); save(P[3+j],f'{ch}-gen3')
print('gens',[im.size for im in P])
