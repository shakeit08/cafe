# 설맞이 아이콘 6개를 시트에서 잘라 ovr.json tool에 넣음 (윷만 X 표시 넣은 수정본에서). 무손실, 원래 크기
import base64,io,json,os
import cv2,numpy as np
from PIL import Image
M='/home/claude/work/merge/';D='/home/claude/work/seol/'
def cells(f):
    a=np.array(Image.open(D+f).convert('RGBA'));H,W=a.shape[:2];out=[]
    for r in(0,1):
        for c in(0,1,2):
            q=a[r*H//2:(r+1)*H//2,c*W//3:(c+1)*W//3].copy();q[...,3][q[...,3]<14]=0
            n,lab,st,_=cv2.connectedComponentsWithStats((q[...,3]>60).astype(np.uint8));big=[i for i in range(1,n) if st[i,4]>st[1:,4].max()*.008]
            keep=cv2.dilate(np.isin(lab,big).astype(np.uint8),np.ones((5,5),np.uint8));q[...,3]*=keep
            ys,xs=np.where(q[...,3]>0);out.append(Image.fromarray(q[ys.min():ys.max()+1,xs.min():xs.max()+1]))
    return out
a=cells('got/icons_sheet.png');x=cells('got/icons_sheet_x.png')[4]
x=x.resize((a[4].width,round(x.height*a[4].width/x.width)),Image.LANCZOS)
I=dict(zip(('ev_seol','bok','sebae1','sebae2','yut','yut_mal'),(a[0],a[1],a[2],a[3],x,a[5])))
def main():
    O=json.load(open(M+'ovr.json'))
    for k,i in I.items():
        b=io.BytesIO();i.save(b,'WEBP',lossless=True,method=6);O['tool'][k]=base64.b64encode(b.getvalue()).decode();i.save(D+f'cut/icon_{k}.png');print(k,i.size,len(b.getvalue())//1024,'KB')
    json.dump(O,open(M+'ovr.json','w'))
if __name__=='__main__': main()
