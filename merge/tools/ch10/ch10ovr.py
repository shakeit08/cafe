import sys,json,os; sys.path.insert(0,'/home/claude/tools')
from recut import enc
from PIL import Image
C='/home/claude/c10/cut/'; G='/home/claude/work/ch10/got/'
import subprocess; subprocess.run(['python3','-I','ovrio.py','join'],check=True)  # 묶음별 ovr/ -> ovr.json
o=json.load(open('ovr.json')); s=json.load(open('stdim.json'))
W10=['quokka','raccoon','fennec','swan','flyingsquirrel','walrus']
NPC=['grandma','seaturtle']   # 대화 전용 얼굴(걷기 없음): 62 꿀단 할머니, 63 바다랑
# 얼굴 56·57(크리스마스 옷 얼굴) → 새 이웃(56~61)·대화 전용 얼굴(62·63) 뒤로 옮김(64·65). main.js SKINS face도 64·65로.
if len(o['animal'])==58:
    sk=o['animal'][56:58]; skd=o['animalDot'][56:58]
else:
    assert len(o['animal'])==66,len(o['animal']); sk=o['animal'][64:66]; skd=o['animalDot'][64:66]   # 다시 돌릴 때
o['animal']=o['animal'][:56]; o['animalDot']=o['animalDot'][:56]
for k in W10:
    o['walk'][k]=[enc(Image.open(C+f'walk/{k}_{i}.png').convert('RGBA')) for i in range(6)]
for k in W10+NPC:
    o['animal'].append(enc(Image.open(C+f'face/{k}.png').convert('RGBA')))
    o['animalDot'].append(enc(Image.open(C+f'face/{k}_dot.png').convert('RGBA')))
o['animal']+=sk; o['animalDot']+=skd
ST=['starlamp','shellpath','bottlepile','moonbench','buoy','anchor','telescope','starflowers','signpost','lanternrow','windvane','fishnet',
    'cocoacart','mapboard','rowboat','stonepile','starjar','blanket','bell','mailbox','cratestack','seagrass','fence','flag']
for k in ST:
    ims=[Image.open(C+f'st/c10_{k}_{lv}.png').convert('RGBA') for lv in (0,1)]
    o['st']['c10_'+k]=[enc(im) for im in ims]; s['c10_'+k]=[list(im.size) for im in ims]
ds=[Image.open(C+f'map/d10_{i:02d}.png').convert('RGBA') for i in range(16)]
o['map']['d10']=[enc(im) for im in ds]; s['map']['d10']=[list(im.size) for im in ds]
t=Image.open(G+'map_top.png').convert('RGBA'); o['map']['top10']=enc(t); s['map']['top10']=list(t.size)
o['map']['grass10']=enc(Image.open(G+'map_tile.png').convert('RGBA'))   # 9장 타일의 색만 풍경 띠 아래 색에 맞춘 것
for fn,d in (('ovr.json',o),('stdim.json',s)):
    open(fn+'.tmp','w').write(json.dumps(d)); os.replace(fn+'.tmp',fn)
print(len(o['animal']),len(o['animalDot']))
subprocess.run(['python3','-I','ovrio.py','split'],check=True)  # 저장소에는 묶음별 ovr/ 로 올림
# 이야기 일러스트: 원본 크기 무손실 + 앨범용 작은 그림
for n,f in ((26,'ev26'),(27,'ev27'),(28,'ev28'),(29,'ev29')):
    im=Image.open(G+f+'.png').convert('RGB'); im.save(f'story/ev{n}.webp','WEBP',lossless=True,quality=80,method=6)
    im.resize((420,280),Image.LANCZOS).save(f'story/t_ev{n}.webp','WEBP',quality=90,method=6)
print('story ok')
