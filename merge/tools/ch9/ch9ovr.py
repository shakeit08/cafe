import sys,json,os; sys.path.insert(0,'/home/claude/tools')
from recut import enc
from PIL import Image
C='/home/claude/ch9/cut/'; G='/home/claude/work/ch9/got/'
import subprocess; subprocess.run(['python3','-I','ovrio.py','join'],check=True)  # 묶음별 ovr/ -> ovr.json
o=json.load(open('ovr.json')); s=json.load(open('stdim.json'))
W9=['capybara','crane','chinchilla','goat','panda','mandarinduck']
# 얼굴 50·51(크리스마스 옷 얼굴) → 새 이웃(50~55) 뒤로 옮김(56·57). main.js SKINS face도 56·57로.
assert len(o['animal'])==52 and len(o['animalDot'])==52
sk=o['animal'][50:52]; skd=o['animalDot'][50:52]
o['animal']=o['animal'][:50]; o['animalDot']=o['animalDot'][:50]
for k in W9:
    o['walk'][k]=[enc(Image.open(C+f'walk/{k}_{i}.png').convert('RGBA')) for i in range(6)]
    o['animal'].append(enc(Image.open(C+f'face/{k}.png').convert('RGBA')))
    o['animalDot'].append(enc(Image.open(C+f'face/{k}_dot.png').convert('RGBA')))
o['animal']+=sk; o['animalDot']+=skd
ST=['minibath','jangdok','stonewall','onggi','towelrack','pyeongsang','cheongsa','yuzubask','steamrock','basin','sotdae','onsensign',
    'bonsai','milkcrate','shoebox','pebblepath','waterwheel','toweltower','sunsetbench','eggbask','stepstones','stonetower','flowerpot','onsenflag']
for k in ST:
    ims=[Image.open(C+f'st/c9_{k}_{lv}.png').convert('RGBA') for lv in (0,1)]
    o['st']['c9_'+k]=[enc(im) for im in ims]; s['c9_'+k]=[list(im.size) for im in ims]
ds=[Image.open(C+f'map/d9_{i:02d}.png').convert('RGBA') for i in range(16)]
o['map']['d9']=[enc(im) for im in ds]; s['map']['d9']=[list(im.size) for im in ds]
t=Image.open(G+'map_top9.png').convert('RGBA'); o['map']['top9']=enc(t); s['map']['top9']=list(t.size)
o['map']['grass9']=enc(Image.open(G+'map_tile9.png').convert('RGBA'))
for fn,d in (('ovr.json',o),('stdim.json',s)):
    open(fn+'.tmp','w').write(json.dumps(d)); os.replace(fn+'.tmp',fn)
print(len(o['animal']),len(o['animalDot']))
subprocess.run(['python3','-I','ovrio.py','split'],check=True)  # 저장소에는 묶음별 ovr/ 로 올림
