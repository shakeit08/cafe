# 한복 걷기 시트(3×2) 자르기 → 머리 가로 위치·발바닥을 맞춰 ovr.json walk에 넣음 (무손실, 원래 크기)
#   python3 walk_add.py rabbit_hanbok walk_rabbit_hanbok2_fix.png
import sys,io,json,base64,numpy as np,cv2
from PIL import Image
key,src=sys.argv[1:3];D='/home/claude/work/seol/';M='/home/claude/work/merge/'
a=np.array(Image.open(D+'got/'+src).convert('RGBA'));H,W=a.shape[:2]
n,lab,st,ce=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8))
big=sorted(range(1,n),key=lambda i:-st[i,4])[:6];big.sort(key=lambda i:(ce[i][1]>H/2,ce[i][0]))
grp={i:[i] for i in big}
for i in range(1,n):                      # 반짝이 같은 작은 조각은 가장 가까운 몸에 붙임
    if i in big or st[i,4]<250 or (ce[i][0]>W*.88 and ce[i][1]>H*.86): continue   # 오른쪽 아래 구석은 제미나이 표시
    row=[b for b in big if (ce[b][1]>H/2)==(ce[i][1]>H/2)];gap=lambda b:max(st[b,0]-ce[i][0],ce[i][0]-st[b,0]-st[b,2],0)
    grp[min(row,key=gap)].append(i)
fr=[]
for b in big:
    m=cv2.dilate(np.isin(lab,grp[b]).astype(np.uint8),np.ones((5,5),np.uint8));q=a.copy();q[...,3]=np.where((m>0)&(q[...,3]>14),q[...,3],0)
    x,y,w,h=st[b][:4];hd=(lab[y+int(h*.3):y+int(h*.5)]==b).any(0);xs=np.where(hd)[0];fr.append((q,(xs[0]+xs[-1])/2,y+h,h));print('몸',w,h,'머리 가운데',round(fr[-1][1]),'조각',len(grp[b])-1)
bb=[]
for q,cx,bt,h in fr: ys,xs=np.where(q[...,3]>0);bb.append((xs.min()-cx,ys.min()-bt,xs.max()+1-cx,ys.max()+1-bt))
b=np.array(bb);L,T,R,B=int(np.floor(b[:,0].min())),int(b[:,1].min()),int(np.ceil(b[:,2].max())),int(b[:,3].max());out=[]
for i,(q,cx,bt,h) in enumerate(fr):
    x0=int(round(cx))+L;y0=bt+T;c=Image.fromarray(q).crop((x0,y0,x0+R-L,y0+B-T))
    c=np.array(c);c[c[...,3]==0]=0;c=Image.fromarray(c);c.save(D+f'cut/{key}_{i}.png');bf=io.BytesIO();c.save(bf,'WEBP',lossless=True,method=4);out.append(base64.b64encode(bf.getvalue()).decode())
print('프레임',c.size,[len(o)//1365 for o in out],'KB')
O=json.load(open(M+'ovr.json'));O['walk'][key]=out;json.dump(O,open(M+'ovr.json','w'))
