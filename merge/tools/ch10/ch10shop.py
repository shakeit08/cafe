import sys,os,json; sys.path.insert(0,'/home/claude/tools')
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src=open('/home/claude/tools/shop6.py').read()
exec(src.split("SRC={'hpost'")[0])   # panels, maskimg, cells, biggest
exec(src[src.index('def opening'):src.index("PRE={")])  # opening, signbox
exec(open('/home/claude/tools/gridcut.py').read())
G='/home/claude/work/ch10/got/'
SEED={'starcandy':(380,330),'bottle':(300,320),'moonbread':(245,345),'compass':(385,200),'observatory':(270,340),'lighthouse':(383,262)}
TWIN={'moonbread':(522,345),'observatory':(495,340)}
TOL={'compass':25}   # 창 안쪽 어두운 부분만(창틀·꽃 상자는 앞에 남김)
SIGNBOX={'moonbread':(606,236,112,120),'lighthouse':(445,360,36,82),'observatory':(298,231,172,62)}
# 옆으로 다는 간판: 벽에 붙는 쪽(L=간판 그림의 왼쪽 끝이 벽). 1단계 간판도 줄이지 않고 벽 쪽에 맞춤
BRACKET={'bottle':'L','moonbread':'L','compass':'R'}
NOSHRINK={'lighthouse'}
# 양쪽 창 그림이 다른 가게: 두 창을 한 장으로 합쳐 넣음
DUO={'observatory'}
OPENRECT={}
SIGNTOP=set()
def _inner(p,box,thr,er,extra=(),keepy=0):
    # 건물 그림에서 밝은 부분(기둥·난간·창틀)을 뺀 어두운 안쪽만 고름. er만큼 안으로 줄여 테두리 선을 남김
    x0,y0,x1,y1=box; mean=p.astype(float).mean(2); m=np.zeros(mean.shape,bool); m[y0:y1,x0:x1]=mean[y0:y1,x0:x1]<thr
    for a,b,c,d in extra: m[b:d,a:c]=True
    m=ndimage.binary_opening(m,iterations=1); lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1))
    m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.01])
    hl,hn=ndimage.label(ndimage.binary_fill_holes(m)&~m); hs=ndimage.sum(np.ones_like(m),hl,range(1,hn+1))   # 작은 구멍만 메움(단청 받침 같은 큰 것은 남김)
    cy=ndimage.center_of_mass(np.ones_like(m),hl,range(1,hn+1)) if hn else []
    m=m|np.isin(hl,[j+1 for j in range(hn) if hs[j]<250 or cy[j][0]>=keepy])   # keepy 위쪽의 큰 구멍(단청 받침)만 남김
    return ndimage.binary_erosion(m,iterations=er) if er else m
def open_footbath(p): return _inner(p,(262,224,557,402),135,2,extra=[(356,340,464,402)],keepy=290)
def open_bath(p): return _inner(p,(160,292,304,376),128,2,keepy=0)
def open_bath2(p): return _inner(p,(479,292,624,376),128,2)
def open_yuzu(p): return _inner(p,(245,247,428,346),135,2)
def open_towel(p): return _inner(p,(312,190,418,262),135,2)
OPENFN={}
TWINFN={}
VSQ={'compass':.9}
INSET={}

exec(open('/home/claude/work/merge/tools/ch10/mask10.py').read())
DOOR={'starcandy':150,'bottle':170,'moonbread':155,'compass':115,'observatory':160,'lighthouse':105}
# 소품: (번호, 쪽 L/R, 'r'=건물 옆(뒤) 'f'=앞쪽 바깥, 실제 높이=문 높이 비율)
LAY={'starcandy':[(2,'L','r',.95,{'cx':.185,'foot':.9}),(1,'R','f',.6,{'cx':.685}),(0,'R','f',.5,{'cx':.56})],
     'bottle':[(0,'L','r',.6,{'cx':.175,'foot':.825}),(1,'L','f',.4),(2,'R','r',.5,{'cx':.79,'foot':.85})],
     'moonbread':[(2,'L','r',.62,{'cx':.141,'foot':.85}),(0,'L','f',.42,{'cx':.318,'foot':.835}),(1,'R','f',.42,{'cx':.684,'foot':.835})],
     'compass':[(0,'R','r',.8),(2,'L','f',.5,{'cx':.265}),(1,'L','f',.6,{'cx':.375})],
     'observatory':[(0,'L','r',.7,{'cx':.115,'foot':.875}),(2,'L','f',.34,{'cx':.215,'foot':.955}),(1,'R','r',.82,{'cx':.885,'foot':.93})],
     'lighthouse':[(0,'L','r',1.5,{'cx':.211,'foot':.855}),(1,'R','f',.45),(2,'R','r',.85,{'cx':.83,'foot':.9})]}
PRE={'starcandy':'sd','bottle':'bl','moonbread':'mn','compass':'cm','observatory':'ov','lighthouse':'lh'}
GK={'starcandy':['sdjar','sdcrate','sdpost'],'bottle':['blmail','blbask','bldesk'],'moonbread':['mnbask','mnsack','mnboard'],
    'compass':['cmbarrel','cmglobe','cmtrunk'],'observatory':['ovscope','ovboard','ovcush'],'lighthouse':['lhlamp','lhrope','lhbench']}
HANG={'starcandy','bottle','moonbread','compass','observatory','lighthouse'}
STRIP=set()
GX={k:(.13,.87,.58) for k in SEED}
def _trimpanels(path):
    a=np.array(Image.open(path).convert('RGB')); H,W=a.shape[:2]; h,w=H//2,W//2
    out=[]
    for (y0,y1) in ((0,h),(h,2*h)):
        for c in (0,1):
            p=a[y0:y1,c*w:(c+1)*w]
            n=0
            while n<12:
                r=p[-1-n].astype(int); bl=((r[:,2]-r[:,0])>40).mean()
                if bl>.3 or r.mean()<120: n+=1
                else: break
            if n: p=p[:len(p)-n]
            ph,pw=p.shape[:2]; tgt=round(pw*3/4); extra=tgt-ph
            if extra>0:
                k=20; strip=p[-k-1:-1]
                ext=np.concatenate([strip[::-1] if j%2==0 else strip for j in range(extra//k+1)],0)[:extra]
                p=np.concatenate([p,ext],0)[:tgt]
            else: p=p[:tgt]
            out.append(p)
    return out
def _edgefix(ps):
    out=[]
    for p in ps:
        p=p.copy()
        for x in range(3):
            if np.abs(p[:,x].astype(int)-p[:,4].astype(int)).mean()>15: p[:,x]=p[:,4]
            if np.abs(p[:,-1-x].astype(int)-p[:,-5].astype(int)).mean()>15: p[:,-1-x]=p[:,-5]
        out.append(p)
    return out
def panels(path): return _edgefix(_trimpanels(path))
def blobs(path):
    # 시트에서 큰 덩어리를 위→아래, 왼→오 순으로
    im=Image.open(path).convert('RGBA'); a=np.array(im); A=a[...,3]>10
    lab,n=ndimage.label(A); sz=ndimage.sum(A,lab,range(1,n+1))
    big=[i+1 for i in range(n) if sz[i]>sz.max()*.05]
    items=[]
    for i in big:
        m=lab==i; ys,xs=np.where(m); items.append((ys.min(),xs.min(),ys.max()+1,xs.max()+1))
    # 작은 조각(전구 빛 등)은 가장 가까운 큰 덩어리 상자에 포함
    items.sort(key=lambda b:(round(b[0]/80),b[1]))
    out=[]
    for (y0,x0,y1,x1) in items:
        c=a[y0:y1,x0:x1].copy(); out.append(Image.fromarray(c,'RGBA'))
    return out
BOT={}   # 높이가 남을 때 아래(선반 앞면)에서 먼저 잘라낼 비율
def fitratio(im,r,bot=0):
    # 창문 그림을 창 구멍 비율로 맞춤(늘리지 않고 가장자리를 잘라냄)
    w,h=im.size
    if w/h>r: nw=round(h*r); x0=(w-nw)//2; return im.crop((x0,0,x0+nw,h))
    nh=round(w/r); b=min(h-nh,round(h*bot)); y0=h-nh-b; return im.crop((0,y0,w,h-b))   # 주로 위쪽을 잘라냄(선반은 아래에 있음)
def winsigns(k):
    if k in STRIP:
        b=blobs(G+f'ws_{k}.png'); assert len(b)==4,(k,len(b)); return b[:2],[biggest(b[2]),biggest(b[3])],None
    if k in DUO:
        wc=tcells(G+f'ws_{k}.png',3,2); return [wc[0],wc[3]],[biggest(wc[2]),biggest(wc[5])],[wc[1],wc[4]]
    wc=tcells(G+f'ws_{k}.png',2,2); return [wc[0],wc[1]],[biggest(wc[2]),biggest(wc[3])],None


# 잠수정 정거장 마을 누끼: 세 단계 그림 차이 + 테두리 세로 채우기 + 바닥 단 가로 채우기
def maskcol(A,base,thr=120,minpx=150,frac=.5):
    bar=A.mean(2)<thr
    near=ndimage.binary_dilation(base,iterations=6)
    lab,n=ndimage.label(bar,structure=np.ones((3,3)))
    out=np.zeros_like(bar)
    for j in range(1,n+1):
        cm=lab==j; k=cm.sum()
        if k<minpx or (cm&near).sum()<k*frac: continue
        ys,xs=np.where(cm)
        for x in np.unique(xs):
            yy=ys[xs==x]; out[yy.min():yy.max()+1,x]=True
    out=ndimage.binary_closing(out,iterations=3)
    out=ndimage.binary_fill_holes(out|base)
    return ndimage.binary_dilation(out,iterations=1)
def maskdiff(arrs,thr=40,keep=.02):
    a=[x.astype(int) for x in arrs]
    d=np.maximum(np.abs(a[0]-a[1]).max(2),np.abs(a[1]-a[2]).max(2))
    d=ndimage.uniform_filter(d.astype(float),5)
    m=d>thr
    m=ndimage.binary_opening(m,iterations=3)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1))
    m=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*keep])
    m=ndimage.binary_closing(m,iterations=4)
    m=ndimage.binary_fill_holes(m)
    return m
def masksub(arrs,bases,yP=385):
    D=maskdiff(arrs); out=[]
    for i,A in enumerate(arrs):
        c=maskcol(A.astype(float),bases[i]); m=bases[i]|D
        low=c|m; low[:yP]=False
        for y in range(yP,low.shape[0]):
            xs=np.where(low[y])[0]
            if len(xs): m[y,xs.min():xs.max()+1]=True
        m=ndimage.binary_closing(m,iterations=3); m=ndimage.binary_fill_holes(m)
        out.append(ndimage.binary_dilation(m,iterations=1))
    return out
def trimfringe(A,m,thr=120,maxpx=2500):
    bar=ndimage.binary_dilation(A.astype(float).mean(2)<thr,iterations=1)
    R=m&~bar; lab,n=ndimage.label(R)
    ring=ndimage.binary_dilation(~m,iterations=1)&m
    sz=ndimage.sum(R,lab,range(1,n+1)); touch=set(np.unique(lab[ring&R]))-{0}
    core=set(np.unique(lab[ndimage.binary_erosion(R,iterations=4)]))-{0}
    kill=[j for j in touch if sz[j-1]<maxpx or j not in core]
    m=m&~np.isin(lab,kill)
    m=ndimage.binary_opening(m,iterations=1)
    return ndimage.binary_dilation(m,iterations=1)
def cutbottom(A,m,yP=385,thr=120,pad=2):
    dk=(A.astype(float).mean(2)<thr)&m; m=m.copy(); W=m.shape[1]
    has=m[yP:].any(0); bot=np.full(W,np.nan)
    for x in range(W):
        col=np.where(dk[yP:,x])[0]
        if has[x] and len(col): bot[x]=yP+col.max()
    xs=np.where(has)[0]; ok=~np.isnan(bot)
    if ok.sum()<2: return m
    from scipy.ndimage import median_filter
    b=np.interp(np.arange(W),np.where(ok)[0],bot[ok])
    from scipy.ndimage import maximum_filter
    b=maximum_filter(b,size=41)
    for x in xs: m[int(b[x])+pad+1:,x]=False
    return m

def maskimg3(A,thr=95,it=3,fin=2):
    # 테두리를 두껍게 이어 막은 뒤 채움(지붕 깨진 틈으로 배경이 새는 그림용)
    bar=A.mean(2)<thr; bar=ndimage.binary_dilation(bar,iterations=it)
    lab,n=ndimage.label(~bar); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    m=~np.isin(lab,list(edge)); lab2,n2=ndimage.label(m); sz=ndimage.sum(m,lab2,range(1,n2+1))
    m=np.isin(lab2,[j+1 for j in range(n2) if sz[j]>=sz.max()*.03])
    m=ndimage.binary_fill_holes(m); return ndimage.binary_dilation(m,iterations=fin)
MASK3={}

# 마을 누끼: 칠한 단계 지붕이 배경과 이어져 빠지는 가게는 2단계 모양을 합침
MASKU=set()
SQUEEZE={}
CART='A'
# ---- 바닥 소품 손보기 (사용자 요청) ----
def _alpha(im,t=128): return np.array(im.convert('RGBA'))[...,3]>t
def tip_right(im):  # 가장 오른쪽 불투명 점 (x,y)
    a=_alpha(im); ys,xs=np.where(a); i=np.argmax(xs); return xs[i],ys[ys.size and np.where(xs==xs[i])[0]].mean()
def wall(bm,y,side):
    xs=np.where(bm[int(y)])[0]; return xs.min() if side<0 else xs.max()
def eave(bm,x):  # 그 세로줄에서 위에서부터 이어진 지붕 덩어리의 아랫끝
    col=bm[:,int(x)]; ys=np.where(col)[0]
    if not len(ys): return None
    y=ys[0]
    while y+1<len(col) and col[y+1]: y+=1
    return y
def place(P,sp,s,x0=None,cx=None,bottom=None):
    for lv in ('1','2'):
        im=P['p'][lv][sp]; w,h=im.width*s,im.height*s
        x=x0 if x0 is not None else cx-w/2
        P['rect'][sp][lv]=[round(float(x),1),round(float(bottom-h),1),round(float(w),1),round(float(h),1)]
def rect(P,sp,lv='1'): return P['rect'][sp][lv]
def to_front(P,sp,before):  # sp를 before 바로 앞(먼저 그림 = 뒤쪽)으로
    o=P['order']; o.remove(sp); o.insert(o.index(before),sp)
def t_jelly(P,c):
    bm,ob,S,B=c['bm'],c['ob'],c['S'],c['base_y']
    ledge=(ob[3]+8)*S                       # 판매대 선반 높이
    cl,cr=wall(bm,ob[3]+8,-1)*S,wall(bm,ob[3]+8,1)*S
    # 젤리 수레: 판매대 선반 높이만큼 키운 뒤 조금 줄이고, 수레 몸통이 가게를 가리지 않게 왼쪽에
    im=P['p']['1']['jlcart']; tx,ty=tip_right(im); s=(B-ledge)/(im.height-ty)*.85
    def body_right(im):
        a=_alpha(im); h=a.shape[0]; ys,xs=np.where(a[int(h*.55):]); return xs.max()
    if CART=='B': s=min(s,min((cl-14)/body_right(P['p'][lv]['jlcart']) for lv in ('1','2')))  # 몸통이 가게 왼쪽 벽 밖에 들어가게
    print('jlcart scale',round(s,3))
    for lv in ('1','2'):
        imv=P['p'][lv]['jlcart']; w,h=imv.width*s,imv.height*s
        x=max(10,cl-body_right(imv)*s-4); bot=B+(.035 if CART=='B' else .075)*c['H']
        P['rect']['jlcart'][lv]=[round(float(x),1),round(float(bot-h),1),round(float(w),1),round(float(h),1)]
    # 젤리 탁자: 윗판이 판매대 선반 오른쪽에 걸치게
    im=P['p']['1']['jltable']; s=(B-ledge)/im.height
    place(P,'jltable',s,x0=cr-30,bottom=B)
    # 방울 등: 탁자 뒤, 지붕 밑단까지
    tr=rect(P,'jltable'); e=eave(bm,min(wall(bm,ob[1]+5,1)+6,bm.shape[1]-1)); top=(e if e else ob[1])*S
    im=P['p']['1']['jllamp']; bot=B-.03*c['H']; s=(bot-top)/im.height
    place(P,'jllamp',s,cx=tr[0]+tr[2]*.62,bottom=bot); to_front(P,'jllamp','jltable')
def t_pearl(P,c):
    bm,ob,S,B=c['bm'],c['ob'],c['S'],c['base_y']
    st=rect(P,'prstand'); cx=st[0]+st[2]/2; s0=st[2]/P['p']['1']['prstand'].width*1.15*1.18
    place(P,'prstand',s0,cx=cx,bottom=B); st=rect(P,'prstand')
    wl=wall(bm,(ob[1]+ob[3])/2,-1); e=eave(bm,max(wl-6,0)); top=(e if e else ob[1])*S
    im=P['p']['1']['prpost']; bot=B-.03*c['H']; s=(bot-top)/im.height*1.1*1.18
    place(P,'prpost',s,cx=st[0]+st[2]*.75,bottom=bot); to_front(P,'prpost','prstand')
def t_shellbun(P,c):
    br=rect(P,'sbbarrel'); rk=rect(P,'sbrack'); s=rk[2]/P['p']['1']['sbrack'].width
    place(P,'sbrack',s,x0=br[0]-rk[2]-6,bottom=c['base_y'])
def inner_gap(im):
    a=_alpha(im,60); y=int(a.shape[0]*.5); xs=np.where(a[y])[0]
    runs=np.split(xs,np.where(np.diff(xs)>1)[0]+1); return runs[-1][0]-runs[0][-1]
def t_lantern(P,c):
    bm,ob,S,B,W=c['bm'],c['ob'],c['S'],c['base_y'],c['W']
    im=P['p']['1']['lnstand']; s=(ob[2]-ob[0])*S/inner_gap(im)*.85
    place(P,'lnstand',s,x0=12,bottom=B)
    wr=wall(bm,(ob[1]+ob[3])/2,1); e=eave(bm,min(wr+6,bm.shape[1]-1)); top=(e if e else ob[1])*S
    im=P['p']['1']['lnpost']; s=(B-top)/im.height; w=im.width*s
    place(P,'lnpost',s,x0=wr*S+14,bottom=B)
    to_front(P,'lnpost','lncrate')  # 상자를 별 기둥 앞에 그림
TUNE={}

def t_towel(P,c):
    ps=c['ps']; S=c['S']; sk='twsign'
    d=np.abs(ps[3].astype(int)-ps[2].astype(int)).max(2)>40
    box=(196,318,290,358); m=np.zeros_like(d); m[box[1]:box[3],box[0]:box[2]]=d[box[1]:box[3],box[0]:box[2]]
    m=ndimage.binary_opening(m,iterations=1)
    for lv in ('1','2'):
        sx,sy,sw,sh=P['rect'][sk][lv]; im=P['p'][lv][sk]; f=im.width/sw
        bx0,by0,bx1,by1=box[0]*S,box[1]*S,box[2]*S,box[3]*S
        X0,Y0=min(sx,bx0),min(sy,by0); X1,Y1=max(sx+sw,bx1),max(sy+sh,by1)
        cv=Image.new('RGBA',(round((X1-X0)*f),round((Y1-Y0)*f)),(0,0,0,0))
        br=Image.fromarray(ps[3][box[1]:box[3],box[0]:box[2]].astype(np.uint8)).convert('RGBA'); br.putalpha(Image.fromarray((m[box[1]:box[3],box[0]:box[2]]*255).astype(np.uint8)))
        br=br.resize((round((bx1-bx0)*f),round((by1-by0)*f)),Image.LANCZOS)
        cv.alpha_composite(br,(round((bx0-X0)*f),round((by0-Y0)*f)))
        cv.alpha_composite(im,(round((sx-X0)*f),round((sy-Y0)*f)))
        P['p'][lv][sk]=cv; P['rect'][sk][lv]=[round(X0,1),round(Y0,1),round(X1-X0,1),round(Y1-Y0,1)]
def tcells(path,cols,rows,thr=10):
    g=gridcut(path,cols,rows,thr); return [g[(r,c)] for r in range(rows) for c in range(cols)]
def build(k,gx,gh=.17):
    ps=panels(G+f'base_{k}.png'); ph,pw=ps[0].shape[:2]; S=2; W,H=pw*S,ph*S
    if k in OPENFN: om=OPENFN[k](ps[2])
    elif k in OPENRECT:
        a,b,c,d=OPENRECT[k]; om=np.zeros(ps[2].shape[:2],bool); om[b:d,a:c]=True
    else: om=opening(k,ps[2])
    ys,xs=np.where(om); ob=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    wins,signs,wins2=winsigns(k)
    if k in INSET: wins=[w.crop((INSET[k],INSET[k],w.width-INSET[k],w.height-INSET[k])) for w in wins]   # 그림 가장자리의 어두운 줄 잘라냄
    r=(ob[2]-ob[0])/(ob[3]-ob[1])
    if k in SQUEEZE:  # 가로로 조금 더 넓게 잘라서 창 비율로 줄여 넣음 = 물건이 살짝 좁아 보임(늘리지 않고 줄이기만)
        f=SQUEEZE[k]; wins=[fitratio(w,r/f,BOT.get(k,0)) for w in wins]; wins=[w.resize((round(w.height*r),w.height),Image.LANCZOS) for w in wins]
    else: wins=[fitratio(w,r*VSQ.get(k,1),BOT.get(k,0)) for w in wins]   # VSQ: 위를 덜 잘라내고 세로로 살짝만 눌러 넣음
    grc=tcells(G+f'gr_{k}.png',3,2,10)
    pre=PRE[k]; wk,sk=pre+'win',pre+'sign'; g=GK[k]
    P={'W':W,'H':H,'baseKey':pre+'wall','order':[wk,sk]+g,'ground':list(g),'rect':{},'open':{},'fill':[],'behind':[],'p':{'1':{},'2':{}}}
    mcrop=om[ob[1]:ob[3],ob[0]:ob[2]]
    for lv,wim in zip(('1','2'),wins):
        mm=Image.fromarray((mcrop*255).astype(np.uint8)).resize(wim.size,Image.LANCZOS)
        w2=wim.copy(); a=np.minimum(np.array(w2)[...,3],np.array(mm)); w2.putalpha(Image.fromarray(a)); P['p'][lv][wk]=w2
        P['rect'].setdefault(wk,{})[lv]=[ob[0]*S,ob[1]*S,(ob[2]-ob[0])*S,(ob[3]-ob[1])*S]
    if k in TWIN:
        SEED['_t']=TWIN[k]; tm=TWINFN[k](ps[2]) if k in TWINFN else opening('_t',ps[2]); ty,tx=np.where(tm); tb=(tx.min(),ty.min(),tx.max()+1,ty.max()+1)
        P['twin']={wk:{lv:[tb[0]*S,tb[1]*S,(tb[2]-tb[0])*S,(tb[3]-tb[1])*S] for lv in ('1','2')}}; P['_tb']=tb; om=om|tm
        if k in DUO:   # 오른쪽 창은 다른 그림: 왼쪽 창과 한 장으로 합침(가운데 문 자리는 투명)
            r2=(tb[2]-tb[0])/(tb[3]-tb[1]); tc=tm[tb[1]:tb[3],tb[0]:tb[2]]
            ux0,uy0,ux1,uy1=min(ob[0],tb[0]),min(ob[1],tb[1]),max(ob[2],tb[2]),max(ob[3],tb[3])
            for lv,w2src in zip(('1','2'),wins2):
                L=P['p'][lv][wk]; f=L.width/(ob[2]-ob[0])
                R=fitratio(w2src,r2,0).resize((round((tb[2]-tb[0])*f),round((tb[3]-tb[1])*f)),Image.LANCZOS)
                mm=Image.fromarray((tc*255).astype(np.uint8)).resize(R.size,Image.LANCZOS)
                R.putalpha(Image.fromarray(np.minimum(np.array(R)[...,3],np.array(mm))))
                cv=Image.new('RGBA',(round((ux1-ux0)*f),round((uy1-uy0)*f)),(0,0,0,0))
                cv.alpha_composite(L.resize((round((ob[2]-ob[0])*f),round((ob[3]-ob[1])*f)),Image.LANCZOS),(round((ob[0]-ux0)*f),round((ob[1]-uy0)*f)))
                cv.alpha_composite(R,(round((tb[0]-ux0)*f),round((tb[1]-uy0)*f)))
                P['p'][lv][wk]=cv; P['rect'][wk][lv]=[ux0*S,uy0*S,(ux1-ux0)*S,(uy1-uy0)*S]
            del P['twin']
    sx,sy,sw,sh=SIGNBOX.get(k) or signbox(k,ps,om); s=sw*S/signs[1].width; cx=(sx+sw/2)*S
    for lv,im in zip(('1','2'),signs):
        w,h=im.width*s,im.height*s
        if lv=='1' and w>signs[1].width*s*.85 and k not in BRACKET and k not in NOSHRINK: f=signs[1].width*s*.85/w; w,h=w*f,h*f
        y=sy*S if k in HANG else (sy+sh)*S-h
        x=cx-w/2
        if BRACKET.get(k)=='L': x=sx*S
        if BRACKET.get(k)=='R': x=(sx+sw)*S-w
        P['rect'].setdefault(sk,{})[lv]=[round(x,1),round(y,1),round(w,1),round(h,1)]; P['p'][lv][sk]=im
    M9=mask9(ps); BM=[cut9(ps[i],M9,clip10(k,i),.015) for i in range(3)]
    bm=BM[2]|BM[1]; bys,bxs=np.where(bm); yb=bys.max(); base_y=yb*S
    occ=ndimage.binary_dilation(bm,iterations=3)
    placed=[]; bb=np.where(bm[int(yb-.1*ph):yb+1].any(0))[0]
    for it in LAY[k]:
        j,side,slot,fr=it[:4]; ov=it[4] if len(it)>4 else {}
        im1,im2=grc[j],grc[j+3]
        a=np.array(im2.convert('RGBA'))[...,3]>20; ry,rx=np.where(a); oh=ry.max()-ry.min()
        persp=1.08 if slot=='f' else .94
        sc=fr*DOOR[k]*persp/(oh*.80)   # 패널 px / 그림 px (그림 높이의 약 80%가 물건, 나머지 받침)
        foot=(yb+.10*ph) if slot=='f' else (yb-.005*ph)   # 앞쪽 소품은 건물 밑단보다 아래에(받침이 건물을 가리지 않게)
        if 'foot' in ov: foot=ov['foot']*ph
        foot=min(foot,ph-3)
        w,h=im2.width*sc,im2.height*sc; y0=foot-h
        pb=int(h*.22)  # 받침(바닥면) 높이
        def hit(x0):
            X0,X1=int(max(0,x0)),int(min(pw,x0+w)); Y0,Y1=int(max(0,foot-pb)),int(min(ph,foot))
            r=occ[Y0:Y1,X0:X1].any() or (slot=='r' and x0+w*.85>bb.min() and x0+w*.15<bb.max())
            for q in placed:
                if not (x0+w<q[0] or x0>q[0]+q[2] or foot<q[1]-q[3]*.3 or foot-pb>q[1]): r=True
            return r
        cx=(bxs.min()+bxs.max())/2
        if slot=='f': cx=bb.min()+w*.3 if side=='L' else bb.max()-w*.3
        if side=='L':
            x0=cx-w
            while x0>2 and hit(x0): x0-=2
        else:
            x0=cx if slot=='r' else cx-w
            while x0+w<pw-2 and hit(x0): x0+=2
        if 'cx' in ov: x0=ov['cx']*pw-w/2
        x0=max(2,min(pw-2-w,x0)); placed.append((x0,foot,w,h))
        for lv,im in (('1',im1),('2',im2)):
            ww,hh=im.width*sc*S,im.height*sc*S
            P['rect'].setdefault(g[j],{})[lv]=[round((x0+w/2)*S-ww/2,1),round(foot*S-hh,1),round(ww,1),round(hh,1)]; P['p'][lv][g[j]]=im
    # 뒤(위쪽)에 있는 소품부터 그림
    P['order']=[wk,sk]+sorted(g,key=lambda sp:P['rect'][sp]['2'][1]+P['rect'][sp]['2'][3])
    if k in SIGNTOP: P['order']=[x for x in P['order'] if x!=sk]+[sk]   # 간판을 소품보다 앞에
    if k in TUNE: TUNE[k](P,dict(ps=ps,bm=bm,ob=ob,S=S,W=W,H=H,base_y=base_y,g=g,grc=grc,pw=pw,ph=ph))
    P['_bases']=[Image.fromarray(ps[i].astype(np.uint8)) for i in range(3)]; P['_bm']=BM
    if k in MASKU: P['_bm'][2]=P['_bm'][2]|P['_bm'][1]
    for i in MASK3.get(k,[]): P['_bm'][i]=maskimg3(np.array(P['_bases'][i]).astype(float))
    if k=='sub':
        A3=[np.array(P['_bases'][i]) for i in range(3)]
        P['_bm']=[cutbottom(A3[i],x) for i,x in enumerate(masksub(A3,P['_bm']))]
    P['_sb']=(sx,sy,sw,sh); P['_ob']=ob
    return P
def preview(P,lv):
    W,H=P['W'],P['H']; c=P['_bases'][2 if lv else 0].resize((W,H),Image.LANCZOS).convert('RGBA')
    if lv:
        for sp in P['order']:
            for R in [P['rect'][sp][str(lv)]]+([P['twin'][sp][str(lv)]] if sp in P.get('twin',{}) else []):
                x,y,w,h=R; im=P['p'][str(lv)][sp].resize((max(1,round(w)),max(1,round(h))),Image.LANCZOS)
                c.alpha_composite(im,(round(x),round(y)))
    return c.resize((W//3,H//3),Image.LANCZOS)
if __name__=='__main__':
    os.makedirs('/home/claude/c10/shop',exist_ok=True)
    for k in (sys.argv[1:] or [k for k in SEED if not k.startswith('_')]):
        P=build(k,GX[k]); print(k,P['W'],P['H'],'win',P['_ob'],'r',round((P['_ob'][2]-P['_ob'][0])/(P['_ob'][3]-P['_ob'][1]),2),'twin',P.get('_tb'),'sign',P['_sb'],flush=True)
        a=preview(P,1); b=preview(P,2); c=Image.new('RGBA',(a.width*2,a.height)); c.paste(a,(0,0)); c.paste(b,(a.width,0)); c.save(f'/home/claude/c10/shop/{k}.png')
