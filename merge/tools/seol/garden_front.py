# 앞 화단 두 곳만 배경에서 잘라 투명 그림으로 (소품을 화단 뒤에 놓기 위함)
import cv2,numpy as np
D='/home/claude/work/seol/cut/';Z=2;el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
for n in(1,2):
    im=cv2.imread(D+f'garden_base{n}.png');H,W=im.shape[:2];y0,y1=1240,1545;al=np.zeros((H,W),np.float32)
    for x0,x1,left in((0,520,1),(W-520,W,0)):
        r=im[y0:y1,x0:x1];h,w=r.shape[:2];R=cv2.resize(r,(w*Z,h*Z),interpolation=cv2.INTER_CUBIC)
        dark=(cv2.cvtColor(R,cv2.COLOR_BGR2GRAY)<125).astype(np.uint8)*255;dark=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,el(3))
        P=cv2.copyMakeBorder(dark,2,2,2,2,cv2.BORDER_CONSTANT,value=0);P[:, :2 if left else None][:]=P[:, :2 if left else None]
        if left:P[:,:2]=255
        else:P[:,-2:]=255
        for s in((w*Z//2,2),(w*Z//2,h*Z+1)):
            if P[s[1],s[0]]!=128:cv2.floodFill(P,None,s,128)
        fg=(P[2:-2,2:-2]!=128).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(fg);fg=(lab==1+st[1:,4].argmax()).astype(np.uint8)*255
        F=cv2.copyMakeBorder(fg,8,8,8,8,cv2.BORDER_REPLICATE);F=cv2.GaussianBlur(F,(0,0),1.5)[8:-8,8:-8]
        al[y0:y1,x0:x1]=cv2.resize(np.clip((F.astype(np.float32)-70)/110,0,1),(w,h),interpolation=cv2.INTER_AREA)
    # 가장자리 색은 선 색으로 채워 배경색 띠가 안 남게
    solid=(al>.97).astype(np.uint8);dist,lab=cv2.distanceTransformWithLabels(1-solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(solid);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[ys,xs]]=im[ys,xs];c=np.where((al>0)[...,None],lut[lab],0)
    cv2.imwrite(D+f'garden_front{n}.png',np.dstack([c,(al*255+.5).astype(np.uint8)])[y0:y1])
