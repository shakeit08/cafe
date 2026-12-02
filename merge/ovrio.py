# 그림 데이터(ovr.json)를 묶음별 파일(ovr/*.json)로 나눠 저장 / 다시 합침
# GitHub 한 파일 한도(100MB) 때문에 저장소에는 ovr/ 만 올리고, ovr.json은 빌드 때 만들어 씀(.gitignore).
#   python3 ovrio.py split  : ovr.json -> ovr/walk.json, ovr/st.json, ovr/map.json, ovr/rest.json + ovr/_order.json
#   python3 ovrio.py join   : ovr/ -> ovr.json (ovr/ 쪽이 더 새것이거나 ovr.json이 없을 때만)
#   python3 ovrio.py join -f: 무조건 다시 합침
import json, os, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); OD = os.path.join(D, 'ovr'); OJ = os.path.join(D, 'ovr.json')
BIG = ('walk', 'st', 'map')
def split():
    O = json.load(open(OJ)); os.makedirs(OD, exist_ok=True)
    parts = {k: {k: O[k]} for k in BIG if k in O}; parts['rest'] = {k: v for k, v in O.items() if k not in BIG}
    for n, d in parts.items():
        t = os.path.join(OD, n + '.json.tmp'); open(t, 'w').write(json.dumps(d)); os.replace(t, t[:-4])
    open(os.path.join(OD, '_order.json'), 'w').write(json.dumps(list(O.keys())))
    print('split', {n: os.path.getsize(os.path.join(OD, n + '.json')) // 1000000 for n in parts})
def join(force=False):
    fs = glob.glob(os.path.join(OD, '*.json'))
    if not fs: return
    if not force and os.path.exists(OJ) and os.path.getmtime(OJ) >= max(os.path.getmtime(f) for f in fs): return
    allv = {}
    for f in fs:
        if not os.path.basename(f).startswith('_'): allv.update(json.load(open(f)))
    order = json.load(open(os.path.join(OD, '_order.json')))
    O = {k: allv[k] for k in order if k in allv}; O.update({k: v for k, v in allv.items() if k not in O})
    t = OJ + '.tmp'; open(t, 'w').write(json.dumps(O)); os.replace(t, OJ)
    print('join', len(O), 'keys', file=sys.stderr)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'split': split()
    elif a and a[0] == 'join': join('-f' in a)
    else: print('split | join [-f]')
