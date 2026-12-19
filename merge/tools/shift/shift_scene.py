# 가게 화면에서 건물을 아래로 내림(앞쪽 빈 돌바닥 줄이기): 바탕 그림 위에 하늘(맨 윗줄을 늘림)을 붙이고 아래를 잘라 냄.
# 소품·창문·간판·마을용 자른 그림 위치(y)도 같은 만큼 내려서 서로 어긋나지 않음. 그림은 무손실 WebP로 다시 저장(화질 그대로).
# 쓰는 법: python3 -I shift_scene.py <paint.json> 가게키=내릴비율 ...   (비율은 화면 높이 기준, 예 starcandy=0.06)
import json, sys, base64, io
import numpy as np
from PIL import Image
pj = sys.argv[1]; P = json.load(open(pj))
def dec(s): return Image.open(io.BytesIO(base64.b64decode(s.split(',', 1)[-1]))).convert('RGBA')
def enc(im):
    b = io.BytesIO(); im.save(b, 'WEBP', lossless=True, quality=100, method=6); return base64.b64encode(b.getvalue()).decode()
for arg in sys.argv[2:]:
    k, f = arg.split('='); v = P[k]; H, W = v['H'], v['W']; dy = round(float(f) * H)
    pb = max(r[1] + r[3] for sp in v['rect'] for r in v['rect'][sp].values())
    if pb + dy > H: raise SystemExit(f'{k}: 소품이 화면 밖으로 나감 ({pb + dy:.0f} > {H})')
    nb = []
    for s in v['base']:
        im = dec(s); a = np.array(im); h = a.shape[0]; d = round(dy * h / H)
        top = np.repeat(a[:1], d, 0)
        nb.append(enc(Image.fromarray(np.concatenate([top, a[:h - d]], 0))))
    v['base'] = nb
    for sp in v['rect']:
        for lv in v['rect'][sp]: v['rect'][sp][lv][1] += dy
    for sp in v.get('open', {}): v['open'][sp][1] += dy
    for sp in (v.get('twin') or {}):
        for lv in v['twin'][sp]: v['twin'][sp][lv][1] += dy
    for c in v.get('cut') or []: c['y'] += dy
    for f_ in v.get('fg') or []: f_['y'] += dy
    v['lot'][1] += dy; v['gy'] += dy
    K = W / 320
    for sp, b in v['box'].items():
        if sp == v['baseKey']: continue
        x, y, w, h = map(float, b.split()); v['box'][sp] = f'{x:.1f} {y + dy / K:.1f} {w:.1f} {h:.1f}'
    print(k, 'dy', dy, 'px')
json.dump(P, open(pj, 'w'))
