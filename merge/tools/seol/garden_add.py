# 새해 한옥 정원(PAINT.garden) 넣기: 바탕 2장 + 소품 시트 2장(위 줄 1단계, 아래 줄 2단계) → paint.json
# 쓰는 법: python3 -I tools/seol/garden_add.py   (merge 폴더에서. 끝나면 paintio.py split)
import json, io, base64, subprocess, sys, os
import numpy as np, cv2
from PIL import Image
M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); G = os.path.join(M, '..', 'seol')
subprocess.run([sys.executable, os.path.join(M, 'paintio.py'), 'join'], check=True)
W, H = 1502, 1126
def enc(im):
    b = io.BytesIO(); im.save(b, 'WEBP', lossless=True, quality=100, method=4); return base64.b64encode(b.getvalue()).decode()
def parts(path):
    a = np.array(Image.open(path).convert('RGBA')); h, w = a.shape[:2]
    m = (a[..., 3] > 24).astype(np.uint8); k = max(3, int(w * 0.012)) | 1
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((k, k), np.uint8)))
    out = []
    for i in range(1, n):
        if st[i, 4] < w * h * 0.004: continue
        sel = (lab == i) & (m > 0); ys, xs = np.where(sel); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        c = a[y0:y1, x0:x1].copy(); c[..., 3] = np.where(sel[y0:y1, x0:x1], c[..., 3], 0)
        out.append(((y0 + y1) / 2 > h / 2, (x0 + x1) / 2, Image.fromarray(c)))
    out.sort(key=lambda t: (t[0], t[1])); assert len(out) == 6, len(out)
    return [t[2] for t in out]
A = parts(os.path.join(G, 'got/garden_props1.png')); B = parts(os.path.join(G, 'got/garden_props2b.png'))
def house():     # 한옥 시트: 왼쪽 1단계, 오른쪽 2단계
    im = Image.open(os.path.join(G, 'got/garden_house.png')).convert('RGBA'); out = []
    for x0 in (0, 768):
        a = np.array(im.crop((x0, 0, x0 + 768, im.height))); n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 24).astype(np.uint8))
        k = 1 + st[1:, 4].argmax(); x, y, w, h = st[k][:4]; a[..., 3] = np.where(lab == k, a[..., 3], 0); out.append(Image.fromarray(a[y:y + h, x:x + w]))
    return tuple(out)
SRC = {'hgate': house(), 'hplum': (A[1], A[4]), 'hkite': (A[2], A[5]), 'hjang': (B[0], B[3]), 'htteok': (B[1], B[4]), 'hyut': (B[2], B[5])}
SRC['hkite'] = tuple(i.transpose(Image.FLIP_LEFT_RIGHT) for i in SRC['hkite'])   # 기둥이 바깥(오른쪽), 연이 안쪽
# 자리: (발이 닿는 곳 가운데 x, 바닥 y, 1단계 그림 높이) — 캔버스 1502×1126. 뒤에서 앞 순서로 그림
POS = {'hgate': (751, 806, 620), 'hplum': (202, 850, 400), 'hkite': (1396, 822, 420), 'hjang': (392, 918, 215), 'htteok': (1034, 950, 322), 'hyut': (686, 954, 98)}
ORDER = ['hgate', 'hplum', 'hkite', 'hjang', 'htteok', 'hyut']
def foot(im):   # 그림 아래쪽 4%의 가로 가운데 (기둥·줄기 발 위치)
    a = np.array(im)[..., 3]; h = a.shape[0]; xs = np.where(a[int(h * .96):] > 24)[1]; return (xs.min() + xs.max()) / 2
P = {'W': W, 'H': H, 'baseKey': 'hbase', 'order': ORDER, 'ground': ORDER, 'rect': {}, 'open': {}, 'fill': [], 'box': {'hbase': '0 0 320 240'}, 'p': {'1': {}, '2': {}}, 'behind': [], 'gy': 956.0, 'lot': [50, 169.4, 1400, 846.6]}
b1 = Image.open(os.path.join(G, 'cut/garden_base1.png')).convert('RGB'); b2 = Image.open(os.path.join(G, 'cut/garden_base2.png')).convert('RGB')
P['base'] = [enc(b1), enc(b1), enc(b2)]
# 앞 화단(garden_front.py가 자른 것): 뒤에 있는 소품을 다 그린 뒤 그 위에 덮음
P['behind'] = ['hgate', 'hplum', 'hkite', 'hjang']; r = W / b2.width
f1, f2 = [Image.open(os.path.join(G, f'cut/garden_front{i}.png')) for i in (1, 2)]
P['fg'] = [{'u': enc(f), 'x': 0, 'y': round(1240 * H / b2.height, 2), 'w': W, 'h': round(f.height * H / b2.height, 2)} for f in (f1, f1, f2)]
K = W / 320
for sp in ORDER:
    cx, by, th = POS[sp]; s = th / SRC[sp][0].height; P['rect'][sp] = {}
    for lv, im in zip('12', SRC[sp]):
        w, h = im.width * s, im.height * s; x = cx - foot(im) * s
        P['rect'][sp][lv] = [round(x, 1), round(by - h, 1), round(w, 1), round(h, 1)]; P['p'][lv][sp] = enc(im)
    x, y, w, h = P['rect'][sp]['2']; d = max(w, h) * 1.06
    P['box'][sp] = ' '.join(f'{v / K:.1f}' for v in (x + w / 2 - d / 2, y + h / 2 - d / 2, d, d))
# 마을 지도에서만 쓰는 자리: 노점·멍석을 앞으로 당기고 연 걸이 받침이 둥근 마당 안에 들어오게 (발 가운데 x, 바닥 y, 1단계 높이)
P['townRect'] = {}
for sp, (cx, by, th) in {'hkite': (1272, 850, 375), 'htteok': (965, 990, 300), 'hyut': (640, 996, 98)}.items():
    s = th / SRC[sp][0].height
    P['townRect'][sp] = {lv: [round(float(cx - foot(im) * s), 1), round(by - im.height * s, 1), round(im.width * s, 1), round(im.height * s, 1)] for lv, im in zip('12', SRC[sp])}
pj = os.path.join(M, 'paint.json'); D = json.load(open(pj)); D['garden'] = P; json.dump(D, open(pj, 'w'))
print({sp: P['rect'][sp]['2'] for sp in ORDER})
