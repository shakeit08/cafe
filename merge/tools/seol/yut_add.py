# 윷가락 3개(yut_f 앞·yut_b 뒤·yut_x 뒷도 표시)와 멍석(yut_mat)을 ovr.json tool에 넣음
import io,json,base64,numpy as np,cv2
from PIL import Image
D='/home/claude/work/seol/';M='/home/claude/work/merge/';O=json.load(open(M+'ovr.json'))
def parts(f,k):
    a=np.array(Image.open(D+'got/'+f).convert('RGBA'));n,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8));o=[]
    for b in sorted(sorted(range(1,n),key=lambda i:-st[i,4])[:k],key=lambda i:st[i,0]):
        m=cv2.dilate((lab==b).astype(np.uint8),np.ones((5,5),np.uint8));q=a.copy();q[...,3]=np.where((m>0)&(q[...,3]>14),q[...,3],0);q[q[...,3]==0]=0;ys,xs=np.where(q[...,3]>0);o.append(Image.fromarray(q[ys.min():ys.max()+1,xs.min():xs.max()+1]))
    return o
for k,i in zip(('yut_f','yut_b','yut_x','yut_mat'),parts('yut_sticks.png',3)+parts('yut_mat.png',1)):
    b=io.BytesIO();i.save(b,'WEBP',lossless=True,method=6);O['tool'][k]=base64.b64encode(b.getvalue()).decode();i.save(D+f'cut/icon_{k}.png');print(k,i.size,len(b.getvalue())//1024,'KB')
json.dump(O,open(M+'ovr.json','w'))
