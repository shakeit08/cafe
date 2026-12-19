# 11장 시트 자르기: 걷기·얼굴·거리 소품·지도 장식·버튼 아이콘 → /home/claude/c11/cut/
import sys,json,os; sys.path.insert(0,'/home/claude/tools'); sys.path.insert(0,'/home/claude/work/pipeline/walk')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage
from cut import anchor
exec(open('/home/claude/tools/gridcut.py').read())
G='/home/claude/work/ch11/got/'; O='/home/claude/c11/cut/'
def gapcut(path,cols,rows,thr=60):
    im=Image.open(path).convert('RGBA'); a=np.array(im); A=a[...,3]>thr
    lab,n=ndimage.label(A); sz=ndimage.sum(A,lab,range(1,n+1)); A=np.isin(lab,[i+1 for i in range(n) if sz[i]>=30])
    A=ndimage.binary_dilation(A,iterations=3)&(a[...,3]>8)
    H,W=A.shape; out={}
    # 줄 나누기는 높이 절반이 아니라 덩어리 중심으로(아랫줄 그림이 가운데 선을 넘어와도 잘리지 않게)
    D=ndimage.binary_dilation(A,iterations=6); lab2,n2=ndimage.label(D); cm=ndimage.center_of_mass(D,lab2,range(1,n2+1))
    for r in range(rows):
        ids=[i+1 for i,(y,x) in enumerate(cm) if min(rows-1,int(y*rows/H))==r]
        R=A&np.isin(lab2,ids); col=R.any(0); xs=np.where(col)[0]
        gaps=[]; x=xs[0]
        for q in xs[1:]:
            if q-x>1: gaps.append((q-x,x+1,q))
            x=q
        cut=sorted(sorted(gaps,reverse=True)[:cols-1],key=lambda g:g[1]); edges=[xs[0]]+[(g[1]+g[2])//2 for g in cut]+[xs[-1]+1]
        for c in range(cols):
            sub=R[:,edges[c]:edges[c+1]]; ys,xx=np.where(sub)
            crop=a[ys.min():ys.max()+1,edges[c]+xx.min():edges[c]+xx.max()+1].copy()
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
def sq(im):
    s=max(im.size); c=Image.new('RGBA',(s,s),(0,0,0,0)); c.alpha_composite(im,((s-im.width)//2,(s-im.height)//2)); return c
def nomark(path):
    # 시트 오른쪽 아래 구석(가로 12%·세로 14%)에 따로 떨어진 작은 덩어리 = 제미나이 표시 → 지운 임시 파일
    im=Image.open(path).convert('RGBA'); a=np.array(im); A=a[...,3]>10; lab,n=ndimage.label(A); H,W=A.shape
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        if sl[0].start>H*.86 and sl[1].start>W*.88 and (lab[sl]==i).sum()<W*H*.004: a[...,3][lab==i]=0; print('   mark removed',os.path.basename(path))
    p='/home/claude/c11/_tmp.png'; Image.fromarray(a,'RGBA').save(p); return p
# 걷기: 리스판 6 + 웹앱판 6 (열쇠: 파일)
WR=[('kara','walk_kara'),('dennis','walk_dennis'),('isabella','walk_isabella'),('giulia','walk_giulia'),('dapo','walk_dapo'),('rainier','walk_rainier')]
WA=[('canary','walk_app_canary'),('chefbeaver','walk_app_beaver'),('chamois','walk_app_chamois'),('bolognese','walk_app_bolognese'),('peacock','walk_app_peacock'),('wolf','walk_app_wolf')]
info={}
for k,f in WR+WA:
    g=gridcut(nomark(G+f+'.png'),3,2,thr=40)
    assert len(g)==6,(k,len(g),sorted(g))
    raw=[g[(r,c)] for r in range(2) for c in range(3)]
    fr=norm(raw)
    for i,x in enumerate(fr): x.save(O+f'walk/{k}_{i}.png')
    info[k]={'frame':fr[0].size,'stand_h':raw[3].height,'ratio':round(raw[3].height/fr[0].height,3)}
    print(k,fr[0].size,'stand',raw[3].size,info[k]['ratio'])
json.dump(info,open(O+'walk_info.json','w'))
# 얼굴: smile → animal, open → animalDot
for keys,tag in (([k for k,_ in WR],'risu'),([k for k,_ in WA],'app')):
    for src,suf in ((f'face_{tag}_smile.png',''),(f'face_{tag}_open.png','_dot')):
        g=gridcut(G+src,3,2,thr=40); assert len(g)==6,(src,len(g))
        for i,k in enumerate(keys): sq(g[(i//3,i%3)]).save(O+f'face/{k}{suf}.png')
# 거리 소품: 윗줄 1단계, 아랫줄 2단계. 두 단계의 바닥 돌 위치를 맞춰 같은 크기 캔버스에 놓음
ST=[('street_lamp',['lamp','cafetable','olivepot','cypress']),('street_vespa',['vespa','laundry','tap','column']),
    ('street_crate',['tomatocrate','oiljar','pastarack','flowercart']),('street_easel',['easel','postcards','postbox','bench']),
    ('street_shelf',['plateshelf','geranium','signpost','flagline']),('street_well',['well','bicycle','steps','gramophone'])]
def align(a0,a1):
    # a0(1단계) 아래 30%(바닥 돌)를 a1(2단계)에서 찾아 위치 차이를 구함
    g0=np.array(a0); g1=np.array(a1)
    def flat(g): al=g[...,3:4]/255.; return (g[...,:3]*al+255*(1-al)).astype(np.uint8)
    f0,f1=flat(g0),flat(g1); h=max(12,int(f0.shape[0]*.3)); T=f0[-h:]
    pad=40; B=cv2.copyMakeBorder(f1,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(255,255,255))
    if T.shape[0]>B.shape[0] or T.shape[1]>B.shape[1]: return None
    res=cv2.matchTemplate(B,T,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(res)
    return mx,(loc[0]-pad,loc[1]-pad-(f0.shape[0]-h))   # a0의 왼쪽 위가 a1 좌표에서 놓일 곳
for src,row in ST:
    g=gapcut(G+src+'.png',4,2); assert len(g)==8,(src,len(g))
    for j,k in enumerate(row):
        a0,a1=g[(0,j)],g[(1,j)]; r=align(a0,a1)
        if r and (r[0]>.7 or k=='tap'): dx,dy=r[1]; how='match %.2f'%r[0]
        else: dx=(a1.width-a0.width)//2; dy=a1.height-a0.height; how='bottom (%.2f)'%(r[0] if r else 0)
        x0=min(0,dx); y0=min(0,dy); x1=max(a1.width,dx+a0.width); y1=max(a1.height,dy+a0.height)
        c0=Image.new('RGBA',(x1-x0,y1-y0),(0,0,0,0)); c1=c0.copy()
        c0.alpha_composite(a0,(dx-x0,dy-y0)); c1.alpha_composite(a1,(-x0,-y0))
        c0.save(O+f'st/c11_{k}_0.png'); c1.save(O+f'st/c11_{k}_1.png')
        print(' ',k,a0.size,a1.size,'→',c0.size,how,(dx,dy))
g=gridcut(G+'map_decor.png',4,4,thr=40); assert len(g)==16,len(g)
for i in range(16): g[(i//4,i%4)].save(O+f'map/d11_{i:02d}.png')
g=gridcut(G+'ui/icons_draw_ward_album_mail.png',2,2,thr=40); assert len(g)==4,len(g)
for (r,c),k in {(0,0):'draw',(0,1):'ward',(1,0):'album',(1,1):'mail'}.items(): g[(r,c)].save(O+f'ui/{k}.png')
print('ok')
