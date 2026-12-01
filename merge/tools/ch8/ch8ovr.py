import sys,json,os; sys.path.insert(0,'/home/claude/tools')
from recut import enc
from PIL import Image
C='/home/claude/ch8/cut/'; G='/home/claude/work/ch8/got/'
o=json.load(open('ovr.json')); s=json.load(open('stdim.json'))
W8=['jellyfish','seahorse','pufferfish','axolotl','starfish','dolphin']
# 얼굴 44·45는 크리스마스 옷 얼굴 → 새 이웃(44~49) 뒤로 옮김(50·51). main.js SKINS face도 50·51로.
assert len(o['animal'])==46 and len(o['animalDot'])==46
sk=o['animal'][44:46]; skd=o['animalDot'][44:46]
o['animal']=o['animal'][:44]; o['animalDot']=o['animalDot'][:44]
for k in W8:
    o['walk'][k]=[enc(Image.open(C+f'walk/{k}_{i}.png').convert('RGBA')) for i in range(6)]
    o['animal'].append(enc(Image.open(C+f'face/{k}.png').convert('RGBA')))
    o['animalDot'].append(enc(Image.open(C+f'face/{k}_dot.png').convert('RGBA')))
o['animal']+=sk; o['animalDot']+=skd
ST=['stalag','mossrock','shellrock','mushroom','pearlbench','conchlamp','seaweed','coralpot','shellwell','rockarch','puddle','cavesign',
    'weedcurtain','bubblebell','shellsteps','crystal','helmetpot','chest','anchor','pearlfountain','starrock','jellylamp','stonepile','subbed']
for k in ST:
    ims=[Image.open(C+f'st/c8_{k}_{lv}.png').convert('RGBA') for lv in (0,1)]
    o['st']['c8_'+k]=[enc(im) for im in ims]; s['c8_'+k]=[list(im.size) for im in ims]
ds=[Image.open(C+f'map/d8_{i:02d}.png').convert('RGBA') for i in range(16)]
o['map']['d8']=[enc(im) for im in ds]; s['map']['d8']=[list(im.size) for im in ds]
t=Image.open(G+'map_top8.png').convert('RGBA'); o['map']['top8']=enc(t); s['map']['top8']=list(t.size)
o['map']['grass8']=enc(Image.open(G+'map_tile8.png').convert('RGBA'))
for fn,d in (('ovr.json',o),('stdim.json',s)):
    open(fn+'.tmp','w').write(json.dumps(d)); os.replace(fn+'.tmp',fn)
print(len(o['animal']),len(o['animalDot']))
