# 그림 데이터(ovr.json)를 묶음별 파일(ovr/*.json)로 나눠 저장 / 다시 합침
# GitHub 한 파일 한도(100MB) 때문에 저장소에는 ovr/ 만 올리고, ovr.json은 빌드 때 만들어 씀(.gitignore).
#   python3 ovrio.py split  : ovr.json -> ovr/walk.N.json, ovr/st.N.json, ovr/map.json, ovr/rest.json + ovr/_order.json (30MB 넘는 묶음은 번호를 붙여 나눔)
#   python3 ovrio.py join   : ovr/ -> ovr.json (ovr/ 쪽이 더 새것이거나 ovr.json이 없을 때만)
#   python3 ovrio.py join -f: 무조건 다시 합침
import json, os, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); OD = os.path.join(D, 'ovr'); OJ = os.path.join(D, 'ovr.json')
BIG = ('walk', 'st', 'map')
CAP = 30 * 1000 * 1000   # 한 파일 약 30MB까지. 넘으면 walk.1.json, walk.2.json … 으로 나눔(안의 순서 그대로)
def split():
    O = json.load(open(OJ)); os.makedirs(OD, exist_ok=True)
    parts = {}
    for k in BIG:
        if k not in O: continue
        chunks, cur, sz = [], {}, 0
        for kk, v in O[k].items():
            n = len(json.dumps(v))
            if cur and sz + n > CAP: chunks.append(cur); cur, sz = {}, 0
            cur[kk] = v; sz += n
        chunks.append(cur)
        if len(chunks) == 1: parts[k] = {k: chunks[0]}
        else:
            for i, c in enumerate(chunks, 1): parts['%s.%d' % (k, i)] = {k: c}
    parts['rest'] = {k: v for k, v in O.items() if k not in BIG}
    old = set(os.path.basename(f) for f in glob.glob(os.path.join(OD, '*.json')) if not os.path.basename(f).startswith('_'))
    for n, d in parts.items():
        t = os.path.join(OD, n + '.json.tmp'); open(t, 'w').write(json.dumps(d)); os.replace(t, t[:-4])
    for f in old - {n + '.json' for n in parts}: os.remove(os.path.join(OD, f))
    open(os.path.join(OD, '_order.json'), 'w').write(json.dumps(list(O.keys())))
    print('split', {n: os.path.getsize(os.path.join(OD, n + '.json')) // 1000000 for n in parts})
def join(force=False):
    fs = glob.glob(os.path.join(OD, '*.json'))
    if not fs: return
    if not force and os.path.exists(OJ) and os.path.getmtime(OJ) >= max(os.path.getmtime(f) for f in fs): return
    allv = {}
    num = lambda f: [int(x) if x.isdigit() else x for x in os.path.basename(f)[:-5].split('.')]
    for f in sorted(fs, key=num):
        if os.path.basename(f).startswith('_'): continue
        for k, v in json.load(open(f)).items():
            if k in BIG and isinstance(allv.get(k), dict): allv[k].update(v)   # 나눠 둔 묶음은 순서대로 다시 합침
            else: allv[k] = v
    order = json.load(open(os.path.join(OD, '_order.json')))
    O = {k: allv[k] for k in order if k in allv}; O.update({k: v for k, v in allv.items() if k not in O})
    t = OJ + '.tmp'; open(t, 'w').write(json.dumps(O)); os.replace(t, OJ)
    print('join', len(O), 'keys', file=sys.stderr)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'split': split()
    elif a and a[0] == 'join': join('-f' in a)
    else: print('split | join [-f]')
