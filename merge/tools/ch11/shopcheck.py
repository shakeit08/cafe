exec(open('ch11shop.py').read().rsplit("if __name__",1)[0])
K=list(SEED); tiles=[]; z=[]
for k in K:
    P=build(k,GX[k]); hi=HI[k]; f=hi[0].shape[1]/P['_bm'][0].shape[1]
    row=[]
    for i in range(3):
        m=P['_bm'][i]; im=Image.fromarray(hi[i].astype(np.uint8)).convert('RGBA')
        mm=Image.fromarray((m*255).astype(np.uint8)).resize(im.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6*f)); im.putalpha(mm)
        bg=Image.new('RGBA',im.size,(110,60,160,255)); bg.alpha_composite(im); bg=bg.convert('RGB'); bg.thumbnail((440,440)); row.append(bg)
    tiles.append(row)
    if k in('tower','mask'):
        c=P['_bases'][2].resize((P['W'],P['H'])).convert('RGBA'); sp=P['order'][0]
        x,y,w,h=P['rect'][sp]['2']; c.alpha_composite(P['p']['2'][sp].resize((round(w),round(h)),Image.LANCZOS),(round(x),round(y)))
        z.append(c.crop((int(x-80),int(y-80),int(x+w+80),int(y+h+80))).convert('RGB'))
S=Image.new('RGB',(440*6,340*3),(0,0,0))
for n,row in enumerate(tiles):
    for i,t in enumerate(row): S.paste(t,(n*440,i*340))
S.save('/home/claude/scratch/c_cut.jpg',quality=82)
Z=Image.new('RGB',(sum(i.width for i in z)+10,max(i.height for i in z)));x=0
for i in z: Z.paste(i,(x,0)); x+=i.width+10
Z.save('/home/claude/scratch/c_zoom.jpg',quality=88)
