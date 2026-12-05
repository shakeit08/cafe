import sys,json,os; sys.path.insert(0,'/home/claude/tools'); sys.path.insert(0,'/home/claude/work/pipeline/walk')
import numpy as np
from PIL import Image
from scipy import ndimage
from cut import anchor
exec(open('/home/claude/tools/gridcut.py').read())
G='/home/claude/work/ch10/got/'; O='/home/claude/c10/cut/'

def gapcut(path,cols,rows,thr=60):
    # 칸 간격이 고르지 않은 시트: 줄마다 빈 세로 틈 가운데 가장 넓은 (cols-1)개로 나눔
    im=Image.open(path).convert('RGBA'); a=np.array(im); A=a[...,3]>thr
    lab,n=ndimage.label(A); sz=ndimage.sum(A,lab,range(1,n+1)); A=np.isin(lab,[i+1 for i in range(n) if sz[i]>=30])
    A=ndimage.binary_dilation(A,iterations=3)&(a[...,3]>8)   # 흐린 안개(낮은 알파)는 버리고 가장자리의 부드러운 선만 살림
    H,W=A.shape; out={}
    for r in range(rows):
        y0,y1=r*H//rows,(r+1)*H//rows; col=A[y0:y1].any(0); xs=np.where(col)[0]
        gaps=[]; x=xs[0]
        for q in xs[1:]:
            if q-x>1: gaps.append((q-x,x+1,q))
            x=q
        cut=sorted(g for g in sorted(gaps,reverse=True)[:cols-1]); edges=[xs[0]]+[ (g[1]+g[2])//2 for g in sorted(cut,key=lambda g:g[1])]+[xs[-1]+1]
        for c in range(cols):
            sub=A[y0:y1,edges[c]:edges[c+1]]; ys,xx=np.where(sub)
            crop=a[y0+ys.min():y0+ys.max()+1,edges[c]+xx.min():edges[c]+xx.max()+1].copy()
            crop[...,3]=np.where(sub[ys.min():ys.max()+1,xx.min():xx.max()+1],crop[...,3],0)
            out[(r,c)]=Image.fromarray(crop,'RGBA')
    return out
def norm(frames):
    anc=[anchor(f) for f in frames]
    L=max(ax for ax,_ in anc); R=max(f.width-ax for f,(ax,_) in zip(frames,anc)); T=max(b for _,b in anc)
    outs=[]
    for f,(ax,b) in zip(frames,anc):
        c=Image.new('RGBA',(int(L+R)+1,int(T)+4),(0,0,0,0)); c.alpha_composite(f,(int(L-ax),int(T-b))); outs.append(c)
    bb=None
    for c in outs:
        b=c.getbbox(); bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    return [c.crop(bb) for c in outs]
W9=['quokka','raccoon','fennec','swan','flyingsquirrel','walrus']
for k in W9:
    g=gridcut(G+f'walk_{k}.png',3,2)
    assert len(g)==6,(k,len(g),sorted(g))
    fr=norm([g[(r,c)] for r in range(2) for c in range(3)])
    for i,f in enumerate(fr): f.save(O+f'walk/{k}_{i}.png')
    print(k,fr[0].size)
def sq(im):
    s=max(im.size); c=Image.new('RGBA',(s,s),(0,0,0,0)); c.alpha_composite(im,((s-im.width)//2,(s-im.height)//2)); return c
for src,suf in (('face_closed.png',''),('face_open.png','_dot')):
    g=gridcut(G+src,3,2); assert len(g)==6,(src,len(g))
    for i,k in enumerate(W9): sq(g[(i//3,i%3)]).save(O+f'face/{k}{suf}.png')
ST=[['starlamp','shellpath','bottlepile','moonbench'],['buoy','anchor','telescope','starflowers'],['signpost','lanternrow','windvane','fishnet'],
    ['cocoacart','mapboard','rowboat','stonepile'],['starjar','blanket','bell','mailbox'],['cratestack','seagrass','fence','flag']]
for i,row in enumerate(ST):
    g=gapcut(G+f'st_{i+1}.png',4,2); assert len(g)==8,(i,len(g),sorted(g))
    for j,k in enumerate(row):
        for lv in (0,1): g[(lv,j)].save(O+f'st/c10_{k}_{lv}.png')
g=gridcut(G+'map_deco.png',4,4); assert len(g)==16,len(g)
for i in range(16): g[(i//4,i%4)].save(O+f'map/d10_{i:02d}.png')
# 꿀단 할머니·바다랑 얼굴(대화 전용): 2x2 = 윗줄 곰(웃는 눈, 뜬 눈) / 아랫줄 거북(웃는 눈, 뜬 눈)
g=gridcut(G+'face_gm.png',2,2); assert len(g)==4,len(g)
for r,k in enumerate(('grandma','seaturtle')):
    sq(g[(r,0)]).save(O+f'face/{k}.png'); sq(g[(r,1)]).save(O+f'face/{k}_dot.png')
print('ok')
