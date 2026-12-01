import sys,os,json; sys.path.insert(0,'/home/claude/tools')
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src=open('/home/claude/tools/shop6.py').read()
exec(src.split("SRC={'hpost'")[0])   # panels, maskimg, cells, biggest
exec(src[src.index('def opening'):src.index("PRE={")])  # opening, signbox
exec(open('/home/claude/tools/gridcut.py').read())
G='/home/claude/work/ch8/got/'
SEED={'jelly':(360,335),'pearl':(328,291),'shellbun':(326,328),'moss':(208,370),'lantern':(324,323),'sub':(215,309)}
TWIN={'moss':(515,370)}
TOL={}
SIGNBOX={'sub':(302,224,130,75)}
PRE={'jelly':'jl','pearl':'pr','shellbun':'sb','moss':'ms8','lantern':'ln','sub':'su'}
GK={'jelly':['jlcart','jltable','jllamp'],'pearl':['prstand','prbask','prpost'],'shellbun':['sbrack','sbsack','sbbarrel'],
    'moss':['ms8pot','ms8can','ms8lamp'],'lantern':['lnstand','lncrate','lnpost'],'sub':['suhelm','subuoy','suscope']}
HANG={'jelly','pearl','moss','sub'}
STRIP={'jelly'}
GX={k:(.13,.87,.58) for k in SEED}
GX.update({'jelly':(.12,.88,.68),'pearl':(.13,.87,.40),'moss':(.13,.87,.67),'lantern':(.13,.87,.55)})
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
BOT={'moss':.055,'shellbun':.10}   # 높이가 남을 때 아래(선반 앞면)에서 먼저 잘라낼 비율
def fitratio(im,r,bot=0):
    # 창문 그림을 창 구멍 비율로 맞춤(늘리지 않고 가장자리를 잘라냄)
    w,h=im.size
    if w/h>r: nw=round(h*r); x0=(w-nw)//2; return im.crop((x0,0,x0+nw,h))
    nh=round(w/r); b=min(h-nh,round(h*bot)); y0=h-nh-b; return im.crop((0,y0,w,h-b))   # 주로 위쪽을 잘라냄(선반은 아래에 있음)
def winsigns(k):
    if k in STRIP:
        b=blobs(G+f'ws_{k}.png'); assert len(b)==4,(k,len(b)); return b[:2],[biggest(b[2]),biggest(b[3])]
    wc=tcells(G+f'ws_{k}.png',2,2); return [wc[0],wc[1]],[biggest(wc[2]),biggest(wc[3])]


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
MASK3={'pearl':[0]}

# 마을 누끼: 칠한 단계 지붕이 배경과 이어져 빠지는 가게는 2단계 모양을 합침
MASKU={'jelly'}
SQUEEZE={'jelly':.86}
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
TUNE={'jelly':t_jelly,'pearl':t_pearl,'shellbun':t_shellbun,'lantern':t_lantern}

def tcells(path,cols,rows,thr=10):
    g=gridcut(path,cols,rows,thr); return [g[(r,c)] for r in range(rows) for c in range(cols)]
def build(k,gx,gh=.17):
    ps=panels(G+f'base_{k}.png'); ph,pw=ps[0].shape[:2]; S=2; W,H=pw*S,ph*S
    om=opening(k,ps[2]); ys,xs=np.where(om); ob=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    wins,signs=winsigns(k)
    r=(ob[2]-ob[0])/(ob[3]-ob[1])
    if k in SQUEEZE:  # 가로로 조금 더 넓게 잘라서 창 비율로 줄여 넣음 = 물건이 살짝 좁아 보임(늘리지 않고 줄이기만)
        f=SQUEEZE[k]; wins=[fitratio(w,r/f,BOT.get(k,0)) for w in wins]; wins=[w.resize((round(w.height*r),w.height),Image.LANCZOS) for w in wins]
    else: wins=[fitratio(w,r,BOT.get(k,0)) for w in wins]
    grc=tcells(G+f'gr_{k}.png',3,2,60 if k=='lantern' else 10)
    pre=PRE[k]; wk,sk=pre+'win',pre+'sign'; g=GK[k]
    P={'W':W,'H':H,'baseKey':pre+'wall','order':[wk,sk]+g,'ground':list(g),'rect':{},'open':{},'fill':[],'behind':[],'p':{'1':{},'2':{}}}
    mcrop=om[ob[1]:ob[3],ob[0]:ob[2]]
    for lv,wim in zip(('1','2'),wins):
        mm=Image.fromarray((mcrop*255).astype(np.uint8)).resize(wim.size,Image.LANCZOS)
        w2=wim.copy(); a=np.minimum(np.array(w2)[...,3],np.array(mm)); w2.putalpha(Image.fromarray(a)); P['p'][lv][wk]=w2
        P['rect'].setdefault(wk,{})[lv]=[ob[0]*S,ob[1]*S,(ob[2]-ob[0])*S,(ob[3]-ob[1])*S]
    if k in TWIN:
        SEED['_t']=TWIN[k]; tm=opening('_t',ps[2]); ty,tx=np.where(tm); tb=(tx.min(),ty.min(),tx.max()+1,ty.max()+1)
        P['twin']={wk:{lv:[tb[0]*S,tb[1]*S,(tb[2]-tb[0])*S,(tb[3]-tb[1])*S] for lv in ('1','2')}}; P['_tb']=tb; om=om|tm
    sx,sy,sw,sh=SIGNBOX.get(k) or signbox(k,ps,om); s=sw*S/signs[1].width; cx=(sx+sw/2)*S
    for lv,im in zip(('1','2'),signs):
        w,h=im.width*s,im.height*s
        if lv=='1' and w>signs[1].width*s*.85: f=signs[1].width*s*.85/w; w,h=w*f,h*f
        y=sy*S if k in HANG else (sy+sh)*S-h
        P['rect'].setdefault(sk,{})[lv]=[round(cx-w/2,1),round(y,1),round(w,1),round(h,1)]; P['p'][lv][sk]=im
    bm=maskimg(ps[2]); bys,bxs=np.where(bm); yb=bys.max()
    base_y=min(ph-8,yb+.035*ph)*S
    for j,sp in enumerate(g):
        im1,im2=grc[j],grc[j+3]; s=gh*H/im1.height; cxj=gx[j]*W
        for lv,im in (('1',im1),('2',im2)):
            w,h=im.width*s,im.height*s
            P['rect'].setdefault(sp,{})[lv]=[round(cxj-w/2,1),round(base_y-h,1),round(w,1),round(h,1)]; P['p'][lv][sp]=im
    if k in TUNE: TUNE[k](P,dict(bm=bm,ob=ob,S=S,W=W,H=H,base_y=base_y,g=g,grc=grc,pw=pw,ph=ph))
    P['_bases']=[Image.fromarray(ps[i].astype(np.uint8)) for i in range(3)]; P['_bm']=[maskimg(ps[i]) for i in range(3)]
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
    os.makedirs('/tmp/c8/shop',exist_ok=True)
    for k in (sys.argv[1:] or [k for k in SEED if not k.startswith('_')]):
        P=build(k,GX[k]); print(k,P['W'],P['H'],'win',P['_ob'],'r',round((P['_ob'][2]-P['_ob'][0])/(P['_ob'][3]-P['_ob'][1]),2),'twin',P.get('_tb'),'sign',P['_sb'],flush=True)
        a=preview(P,1); b=preview(P,2); c=Image.new('RGBA',(a.width*2,a.height)); c.paste(a,(0,0)); c.paste(b,(a.width,0)); c.save(f'/tmp/c8/shop/{k}.png')
