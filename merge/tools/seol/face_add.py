# 한복 얼굴 시트(보리 웃음·보리 뜬 눈·솜이 웃음·솜이 뜬 눈) → animal/animalDot 78(보리)·79(솜이). 무손실, 정사각 투명 틀
import io,json,base64,numpy as np,cv2
from PIL import Image
D='/home/claude/work/seol/';M='/home/claude/work/merge/';a=np.array(Image.open(D+'got/faces_hanbok.png').convert('RGBA'))
n,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8));big=sorted(sorted(range(1,n),key=lambda i:-st[i,4])[:4],key=lambda i:st[i,0]);F=[]
for b in big:
    m=cv2.dilate((lab==b).astype(np.uint8),np.ones((5,5),np.uint8));q=a.copy();q[...,3]=np.where((m>0)&(q[...,3]>14),q[...,3],0);q[q[...,3]==0]=0
    ys,xs=np.where(q[...,3]>0);c=Image.fromarray(q[ys.min():ys.max()+1,xs.min():xs.max()+1]);s=max(c.size);o=Image.new('RGBA',(s,s),(0,0,0,0));o.paste(c,((s-c.width)//2,(s-c.height)//2));F.append(o);print(c.size)
def enc(i): b=io.BytesIO();i.save(b,'WEBP',lossless=True,method=6);return base64.b64encode(b.getvalue()).decode()
O=json.load(open(M+'ovr.json'))
print(type(O['animal']).__name__,len(O['animal']),len(O['animalDot']))
for k,(s,d) in {78:(0,1),79:(2,3)}.items():
    for g,i in(('animal',s),('animalDot',d)):
        F[i].save(D+f'cut/face_{k}_{g}.png')
        if isinstance(O[g],list):
            while len(O[g])<=k: O[g].append(None)
            O[g][k]=enc(F[i])
        else: O[g][str(k)]=enc(F[i])
json.dump(O,open(M+'ovr.json','w'))
