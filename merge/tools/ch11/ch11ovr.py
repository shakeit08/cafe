# 11장 그림을 ovr.json·stdim.json·story/에 넣음. merge/ 에서 실행: python3 -I tools/ch11/ch11ovr.py
import sys,json,os; sys.path.insert(0,'/home/claude/tools')
from recut import enc
from PIL import Image
C='/home/claude/c11/cut/'; G='/home/claude/work/ch11/got/'
import subprocess; subprocess.run(['python3','-I','ovrio.py','join'],check=True)
o=json.load(open('ovr.json')); s=json.load(open('stdim.json'))
WR=['kara','dennis','isabella','giulia','dapo','rainier']               # 리스판 이웃: 얼굴 64~69
WA=['canary','chefbeaver','chamois','bolognese','peacock','wolf']       # 웹앱판 이웃: 얼굴 70~75
# 옷 얼굴(64·65)을 새 이웃 뒤로 옮김(76·77). main.js SKINS face도 76·77로.
if len(o['animal'])==66: sk=o['animal'][64:66]; skd=o['animalDot'][64:66]
else: assert len(o['animal'])==78,len(o['animal']); sk=o['animal'][76:78]; skd=o['animalDot'][76:78]   # 다시 돌릴 때
o['animal']=o['animal'][:64]; o['animalDot']=o['animalDot'][:64]
for k in WR+WA:
    o['walk'][k]=[enc(Image.open(C+f'walk/{k}_{i}.png').convert('RGBA')) for i in range(6)]
    o['animal'].append(enc(Image.open(C+f'face/{k}.png').convert('RGBA')))
    o['animalDot'].append(enc(Image.open(C+f'face/{k}_dot.png').convert('RGBA')))
o['animal']+=sk; o['animalDot']+=skd
ST=['lamp','cafetable','olivepot','cypress','vespa','laundry','tap','column','tomatocrate','oiljar','pastarack','flowercart',
    'easel','postcards','postbox','bench','plateshelf','geranium','signpost','flagline','well','bicycle','steps','gramophone']
for k in ST:
    ims=[Image.open(C+f'st/c11_{k}_{lv}.png').convert('RGBA') for lv in (0,1)]
    o['st']['c11_'+k]=[enc(im) for im in ims]; s['c11_'+k]=[list(im.size) for im in ims]
ds=[Image.open(C+f'map/d11_{i:02d}.png').convert('RGBA') for i in range(16)]
o['map']['d11']=[enc(im) for im in ds]; s['map']['d11']=[list(im.size) for im in ds]
t=Image.open(G+'scenery_strip.png').convert('RGBA'); o['map']['top11']=enc(t); s['map']['top11']=list(t.size)
o['map']['grass11']=enc(Image.open(G+'floor_plain.png').convert('RGBA'))
o['map']['cobble11']=enc(Image.open(G+'road_fan.png').convert('RGBA'))   # 11장 길 바닥(부채꼴 돌길)
# 버튼 아이콘 4개 교체(뽑기·옷장·앨범·우편함)
for g,k in (('wheel','draw'),('wheel','ward'),('wheel','album'),('tool','mail')):
    o[g][k]=enc(Image.open(C+f'ui/{k}.png').convert('RGBA'))
for fn,d in (('ovr.json',o),('stdim.json',s)):
    open(fn+'.tmp','w').write(json.dumps(d)); os.replace(fn+'.tmp',fn)
print(len(o['animal']),len(o['animalDot']))
subprocess.run(['python3','-I','ovrio.py','split'],check=True)
# 이야기 그림: 리스판 ev30~32, 웹앱판 ev30a~32a
for n in (30,31,32):
    for src,suf in ((f'ev{n}_r.png',''),(f'ev{n}_a.png','a')):
        im=Image.open(G+src).convert('RGB'); im.save(f'story/ev{n}{suf}.webp','WEBP',lossless=True,quality=80,method=6)
        im.resize((420,280),Image.LANCZOS).save(f'story/t_ev{n}{suf}.webp','WEBP',quality=90,method=6); print(src,im.size)
