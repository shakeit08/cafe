import cv2,numpy as np
def unmark(new_path, base_path, boxes, out_path, pv, C):
    p=cv2.imread(new_path)[:,:,:3].astype(np.float32); H,W=p.shape[:2]
    b=cv2.resize(cv2.imread(base_path)[:,:,:3],(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    out=p.copy(); views=[]
    for (x0,y0,x1,y1) in boxes:
        P=p[y0:y1,x0:x1]; Bq=b[y0:y1,x0:x1]
        m=np.zeros(P.shape[:2],np.uint8); cv2.circle(m,C.pop(0),62,1,-1)
        ring=cv2.dilate(m,np.ones((15,15),np.uint8))-m
        off=(P-Bq)[ring>0].mean(axis=0); print('box',(x0,y0,x1,y1),'mask area',int(m.sum()),'offset',off.round(1),'ring resid std',(P-Bq)[ring>0].std().round(1))
        al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
        R=np.clip((Bq+off)*al+P*(1-al),0,255)
        out[y0:y1,x0:x1]=R; views.append(np.hstack([P,R]).astype(np.uint8))
    cv2.imwrite(out_path,out.astype(np.uint8))
    w=max(v.shape[1] for v in views)
    cv2.imwrite(pv,cv2.resize(np.vstack([cv2.copyMakeBorder(v,0,0,0,w-v.shape[1],cv2.BORDER_CONSTANT) for v in views]),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
U='/mnt/user-data/uploads/'
unmark(U+'17ea8bc8-image.png',U+'a7ed02e5-image.png',[(2290,1470,2440,1620)],'ev30_r.png','um1.jpg',[(94,82)])
unmark(U+'bf94f7e4-image.png',U+'946ef13b-image.png',[(2180,1340,2330,1500),(2300,1460,2440,1610)],'ev31_r.png','um2.jpg',[(76,85),(91,90)])
