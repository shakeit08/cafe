# 가게 그림 데이터(paint.json)를 장별 파일(paint/chN.json)로 나눠 저장 / 다시 합침
# GitHub 한 파일 한도(100MB) 때문에 저장소에는 paint/ 만 올리고, paint.json은 빌드 때 만들어 씀(.gitignore).
#   python3 paintio.py split  : paint.json -> paint/chN.json + paint/_order.json
#   python3 paintio.py join   : paint/ -> paint.json (paint/ 쪽이 더 새것이거나 paint.json이 없을 때만)
#   python3 paintio.py join -f: 무조건 다시 합침
import json, os, re, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); PD = os.path.join(D, 'paint'); PJ = os.path.join(D, 'paint.json')
def area_ch():
    s = open(os.path.join(D, 'main.js'), encoding='utf-8').read()
    return {k: (c or '1') for k, _, c in re.findall(r"\{ k: '(\w+)'(, ch: (\d+))?, name:", s)}
def split():
    P = json.load(open(PJ)); mp = area_ch(); os.makedirs(PD, exist_ok=True)
    parts = {}
    for k, v in P.items(): parts.setdefault('ch' + mp.get(k, '0'), {})[k] = v
    old = set(os.path.basename(f) for f in glob.glob(os.path.join(PD, 'ch*.json')))
    for n, d in parts.items():
        t = os.path.join(PD, n + '.json.tmp'); open(t, 'w').write(json.dumps(d)); os.replace(t, t[:-4])
    for f in old - {n + '.json' for n in parts}: os.remove(os.path.join(PD, f))
    open(os.path.join(PD, '_order.json'), 'w').write(json.dumps(list(P.keys())))
    print('split', {n: len(d) for n, d in sorted(parts.items())})
def join(force=False):
    fs = glob.glob(os.path.join(PD, '*.json'))
    if not fs: return
    if not force and os.path.exists(PJ) and os.path.getmtime(PJ) >= max(os.path.getmtime(f) for f in fs): return
    allv = {}
    for f in fs:
        if not os.path.basename(f).startswith('_'): allv.update(json.load(open(f)))
    order = json.load(open(os.path.join(PD, '_order.json')))
    P = {k: allv[k] for k in order if k in allv}; P.update({k: v for k, v in allv.items() if k not in P})
    t = PJ + '.tmp'; open(t, 'w').write(json.dumps(P)); os.replace(t, PJ)
    print('join', len(P), 'areas', file=sys.stderr)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'split': split()
    elif a and a[0] == 'join': join('-f' in a)
    else: print(__doc__ or 'split | join [-f]')
