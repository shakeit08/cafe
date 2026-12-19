# 11장 가게 6곳: 10장 도구(ch10shop.py)를 그대로 쓰고 값만 바꿈. 큰 시트(2496)는 분석만 768 폭으로 하고 그림은 원본 크기로 넣음
import sys,os,json; sys.path.insert(0,'/home/claude/tools')
import cv2
exec(open('/home/claude/work/merge/tools/ch10/ch10shop.py').read().split("if __name__")[0])
G='/home/claude/c11/src/'
_panels10=panels; HI={}
def panels(path):
    hi=_panels10(path); HI[os.path.basename(path)[5:-4]]=hi
    if hi[0].shape[1]<=800: return hi
    return [cv2.resize(p.astype(np.uint8),(768,576),interpolation=cv2.INTER_AREA) for p in hi]
PADF={}
def _skyrow(p):
    # 맨 윗줄에서 하늘이 아닌 칸(지붕 꼭대기 등)은 양옆 하늘색으로 메운 한 줄
    r=p[1].astype(np.float32); med=np.median(r,0); bad=np.abs(r-med).sum(1)>40; bad=ndimage.binary_dilation(bad,iterations=6)
    x=np.arange(len(r)); out=r.copy()
    if bad.any() and (~bad).any():
        for c in range(3): out[bad,c]=np.interp(x[bad],x[~bad],r[~bad,c])
    return out[None].astype(p.dtype)
def _trimpanels(path):
    # 칸마다 둘러진 흰 테두리를 잘라낸 뒤 네 칸을 같은 크기로 맞추고, 4:3이 되게 아래 바닥을 이어 붙임
    a=np.array(Image.open(path).convert('RGB')); H,W=a.shape[:2]; h,w=H//2,W//2; qs=[]
    def band(v,lim):
        idx=np.where(v[:lim])[0]; return int(idx.max()+1) if len(idx) else 0
    for y0 in (0,h):
        for x0 in (0,w):
            p=a[y0:y0+h,x0:x0+w]; wh=p.min(2)>225; lim=max(40,w//30); pad=max(2,w//380)
            rows=wh.mean(1)>.5; cols=wh.mean(0)>.5
            t,b,l,r=band(rows,lim)+pad,band(rows[::-1],lim)+pad,band(cols,lim)+pad,band(cols[::-1],lim)+pad
            b+=max(7,w//100)   # 칸 맨 아래 몇 줄은 살짝 어두워서, 이어 붙일 때 가로줄이 되지 않게 더 잘라냄
            qs.append(p[t:h-b,l:w-r])
    ph=min(q.shape[0] for q in qs); pw=min(q.shape[1] for q in qs); out=[]
    for p in qs:
        p=p[:ph,:pw]; tgt=round(pw*3/4); extra=tgt-ph
        # 위쪽에 하늘(맨 윗줄 색을 그대로 늘림)을 붙여 건물을 아래로 내리고, 모자란 만큼만 아래 바닥을 이어 붙임 → 아래 빈 돌바닥이 덜 넓게
        top=max(extra//2,round(.055*tgt)); bot=max(0,tgt-ph-top); k=max(20,pw//38); strip=p[-k-1:-1]
        ext=np.concatenate([strip[::-1] if j%2==0 else strip for j in range(bot//k+1)],0)[:bot]
        p=np.concatenate([np.repeat(_skyrow(p),top,0),p,ext],0)[:tgt]; PADF[os.path.basename(path)[5:-4]]=(top/tgt,min(1,(top+ph)/tgt))
        out.append(p)
    return out
def panels(path):
    hi=_edgefix(_trimpanels(path)); HI[os.path.basename(path)[5:-4]]=hi
    if hi[0].shape[1]<=800: return hi
    pw=hi[0].shape[1]; f=768/pw
    return [cv2.resize(p.astype(np.uint8),(768,round(p.shape[0]*f)),interpolation=cv2.INTER_AREA) for p in hi]
EXTFIX={'fountain':(.30,.76)}   # 이어 붙인 바닥에서 이 가로 구간(분수대 밑단이 비치는 곳)은 옆 바닥으로 덮음
_tp=_trimpanels
def _trimpanels(path):
    out=_tp(path); k=os.path.basename(path)[5:-4]
    if k in EXTFIX:
        a,b=EXTFIX[k]; res=[]
        for p in out:
            p=p.copy(); pw=p.shape[1]; ph0=round(pw*3/4); x0,x1=int(a*pw),int(b*pw); n=x1-x0
            src=np.concatenate([p[:,:x0][:,::-1],p[:,:x0]],1)
            while src.shape[1]<n: src=np.concatenate([src,src[:,::-1]],1)
            y0=p.shape[0]-(ph0-_RAWH[k]) if k in _RAWH else None
            res.append((p,src,x0,n))
        out=[]
        for p,src,x0,n in res:
            y0=int(PADF[k][1]*p.shape[0]); p[y0:,x0:x0+n]=src[y0:,:n]; out.append(p)
    return out
_EXT0={'fountain':497}; _RAWH={}
SEED={'lemon':(290,280),'pizza':(242,335),'tower':(379,265),'duomo':(242,330),'mask':(372,150),'fountain':(369,135)}
TWIN={'duomo':(458,330)}; DUO={'duomo'}; TOL={}; SIGNBOX={}
BRACKET={'lemon':'L','pizza':'R','tower':'R','mask':'L'}; NOSHRINK={'duomo','fountain'}
OPENFN={}; TWINFN={}; VSQ={}; INSET={}; OPENRECT={}; SIGNTOP=set(); STRIP=set(); MASK3={}; MASKU=set(); SQUEEZE={}; TUNE={}; BOT={}
DOOR={'lemon':130,'pizza':135,'tower':95,'duomo':100,'mask':90,'fountain':120}
PRE={'lemon':'lm','pizza':'pz','tower':'cf','duomo':'dm','mask':'mq','fountain':'ft'}
GK={'lemon':['lmcrate','lmstool','lmpot'],'pizza':['pzlogs','pzbask','pzrack'],'tower':['cfbarrel','cfcart','cfstone'],
    'duomo':['dmstand','dmtrolley','dmurn'],'mask':['mqboat','mqrack','mqchest'],'fountain':['ftwell','ftbench','ftlamp']}
HANG={'lemon','pizza','tower','duomo','mask','fountain'}
LAY={'lemon':[(2,'L','f',.9,{'cx':.275,'foot':.86}),(0,'R','f',.57,{'cx':.8,'foot':.84}),(1,'L','f',.6,{'cx':.13,'foot':.88})],
     'pizza':[(0,'R','f',.5,{'cx':.9,'foot':.88}),(1,'L','f',.42,{'cx':.2,'foot':.85}),(2,'R','f',.72)],
     'tower':[(1,'L','f',1.035,{'cx':.15,'foot':.88}),(0,'L','f',.75,{'cx':.31,'foot':.89}),(2,'R','r',1.0)],
     'duomo':[(2,'L','f',.92,{'cx':.11,'foot':.9}),(0,'L','f',1.0,{'cx':.26,'foot':.88}),(1,'R','f',.9)],
     'mask':[(0,'L','r',1.0,{'cx':.2,'foot':.85}),(1,'R','f',1.15,{'cx':.86,'foot':.95}),(2,'R','f',.83,{'cx':.7,'foot':.93})],
     'fountain':[(0,'L','f',1.12,{'cx':.12,'foot':.9}),(1,'R','f',.84,{'cx':.8,'foot':.92}),(2,'R','r',1.2,{'cx':.86,'foot':.83})]}
TILT={'tower':-6.5}   # 기운 탑: 창문 그림도 탑 기울기만큼 돌려 넣음(시계 방향이 음수)
_ws=winsigns
def winsigns(k):
    wins,signs,w2=_ws(k)
    if k in TILT:
        import math
        out=[]
        for w in wins:
            r=w.rotate(TILT[k],resample=Image.BICUBIC,expand=True); t=abs(math.radians(TILT[k])); W0,H0=w.size
            # 돌린 뒤 빈 모서리가 안 들어오는 가장 큰 가운데 네모
            cw=(W0*math.cos(t)-H0*math.sin(t))/math.cos(2*t); ch=(H0*math.cos(t)-W0*math.sin(t))/math.cos(2*t)
            cx,cy=r.width/2,r.height/2; out.append(r.crop((round(cx-cw/2)+1,round(cy-ch/2)+1,round(cx+cw/2)-1,round(cy+ch/2)-1)))
        wins=out
    return wins,signs,w2
GX={k:(.13,.87,.58) for k in SEED}
# 건물 누끼 손질: 정해 둔 구역 안의 하늘·바다색을 빼고(덩굴 시렁 사이 하늘, 기둥 옆 바다), 가는 선으로만 붙은 부스러기를 떼어 냄
BLUE={'lemon':(0,0,1,.36),'mask':(.63,.3,1,1)}
_build=build; _S0=dict(SEED); _T0=dict(TWIN); _L0={k:list(v) for k,v in LAY.items()}
def build(k,gx,gh=.17):
    panels(G+f'base_{k}.png'); f=PADF.get(k,(0,1))[0]; ph=576 if HI[k][0].shape[1]>800 else HI[k][0].shape[0]; dy=round(f*ph)
    SEED[k]=(_S0[k][0],_S0[k][1]+dy)
    if k in _T0: TWIN[k]=(_T0[k][0],_T0[k][1]+dy)
    LAY[k]=[t if len(t)<5 or 'foot' not in t[4] else t[:4]+(dict(t[4],foot=t[4]['foot']+f*.6),) for t in _L0[k]]
    P=_build(k,gx,gh)
    for i in range(3):
        m=P['_bm'][i].copy(); p=np.array(P['_bases'][i]).astype(int); H,W=m.shape
        if k in BLUE:
            x0,y0,x1,y1=BLUE[k]; r,g,b=p[...,0],p[...,1],p[...,2]
            blue=(b-r>45)&(b>170)&(g>140); z=np.zeros_like(m); z[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=True
            blue=ndimage.binary_dilation(ndimage.binary_opening(blue&z&m,iterations=1),iterations=2)&z
            m&=~blue
        core=ndimage.binary_opening(m,iterations=4); lab,n=ndimage.label(core); sz=ndimage.sum(core,lab,range(1,n+1))
        core=np.isin(lab,[j+1 for j in range(n) if sz[j]>=sz.max()*.01])
        m=m&ndimage.binary_dilation(core,iterations=7)
        P['_bm'][i]=m
    return P
if __name__=='__main__':
    for k in (sys.argv[1:] or list(SEED)):
        P=build(k,GX[k]); print(k,P['W'],P['H'],'win',P['_ob'],'twin',P.get('_tb'),'sign',P['_sb'],flush=True)
        a=preview(P,1); b=preview(P,2); c=Image.new('RGBA',(a.width*2,a.height)); c.paste(a,(0,0)); c.paste(b,(a.width,0)); c.convert('RGB').save(f'/home/claude/c11/shop/{k}.jpg',quality=85)
