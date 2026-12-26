import json, sys, os, re, base64, hashlib
def pre(v):
    if isinstance(v, str): return 'data:image/webp;base64,' + v if len(v) > 200 and not v.startswith('data:') else v
    if isinstance(v, list): return [pre(x) for x in v]
    if isinstance(v, dict): return {k: pre(x) for k, x in v.items()}
    return v
C = lambda f: (f[:-5] + '_c.json') if os.path.exists(f[:-5] + '_c.json') and not os.environ.get('MC_RAW') else f
L = lambda f: json.load(open(C(f)))
O, P, T1, T2 = L('ovr.json'), L('paint.json'), L('townbg.json'), L('townbg2.json')
# 판(리스 플러그인 / 웹앱)마다 이웃이 다른 장: 쓰지 않는 판의 이웃 그림(걷기·얼굴)은 빼고 만듦. MC_ED=risu|app
ED = os.environ.get('MC_ED', '')
ED_WALK = {'risu': ['kara', 'dennis', 'isabella', 'giulia', 'dapo', 'rainier'], 'app': ['canary', 'chefbeaver', 'chamois', 'bolognese', 'peacock', 'wolf']}
ED_FACE = {'risu': range(64, 70), 'app': range(70, 76)}
for ed in ED_WALK:
    if ED and ed != ED:
        for k in ED_WALK[ed]: O['walk'].pop(k, None)
        for fk in ('animal', 'animalDot'):
            for i in ED_FACE[ed]:
                if i < len(O[fk]): O[fk][i] = ''
EXT = {}

# ---- MC_EXT=1 (리스 플러그인): 마을·가게 그림을 장별 묶음 파일로 빼고 토큰(@번호)으로 바꿔 둠
if os.environ.get('MC_EXT'):
    OUT = os.environ.get('MC_EXT_DIR', 'ext')
    main = open('main.js').read(); art = open('art.js').read()
    area_ch = {k: int(c) for k, c in re.findall(r"k: '(\w+)', ch: (\d+)", main)}
    shop_ch = lambda a: area_ch.get(a, 1)
    walk_ch = {k: shop_ch(a) for k, a in re.findall(r"key: '(\w+)', name: '[^']*', art: [^,]+, ch2: '(\w+)'", art)}
    groups, n = {}, [0]
    # 이미 배포된 묶음(packlock.json)에 있는 그림은 그때 번호를 그대로 씀. 새 그림은 내용으로 번호를 붙여, 그림이 늘어도 다른 묶음이 바뀌지 않음
    LOCK = json.load(open('packlock.json')) if os.path.exists('packlock.json') else {}
    LT = {}
    for pn, its in LOCK.items():
        for t, h in its: LT.setdefault((pn.split('-')[0], h), []).append(t)
    # MC_EXT_URL=1: 묶음 파일 대신 그림을 한 장씩 파일로 두고, 주소('~이름')를 바로 씀
    URLMODE = os.environ.get('MC_EXT_URL')
    FDIR = os.path.join(OUT, 'f')
    if URLMODE: os.makedirs(FDIR, exist_ok=True)
    def one(b):
        f = hashlib.sha1(b).hexdigest()[:12] + ('.png' if b[:4] == b'\x89PNG' else '.webp')
        fp = os.path.join(FDIR, f)
        if not os.path.exists(fp): open(fp, 'wb').write(b)
        return '~' + f
    def take(s, g):
        if g == 'common' or not (isinstance(s, str) and len(s) > 200): return s
        b = base64.b64decode(s.split(',')[-1])
        if URLMODE: return one(b)
        h = hashlib.sha1(b).hexdigest(); old = LT.get((g, h))
        t = old.pop(0) if old else '@h' + h[:12]
        gl = groups.setdefault(g, [])
        if all(x[0] != t for x in gl): gl.append((t, b))
        return t
    def deep(v, g):
        if isinstance(v, list): return [deep(x, g) for x in v]
        if isinstance(v, dict): return {k: deep(x, g) for k, x in v.items()}
        return take(v, g)
    for a in list(P):
        raw = P[a].get('base'), P[a].get('fg')
        P[a] = deep(P[a], 'garden' if a == 'garden' else 'ch%d' % shop_ch(a))
        # 새해 한옥 정원은 꾸미기 전·1단계 배경이 같은 그림이라 한 번만 담음
        if a == 'garden' and not URLMODE:
            for t, (l, u) in (('base', (raw[0], lambda x: x)), ('fg', (raw[1], lambda x: x['u']))):
                if u(l[0]) == u(l[1]):
                    g = groups['garden']; dead = u(P[a][t][1]); g[:] = [x for x in g if x[0] != dead or dead == u(P[a][t][0])]
                    if t == 'base': P[a][t][1] = P[a][t][0]
                    else: P[a][t][1]['u'] = P[a][t][0]['u']
    O['walk'] = {k: deep(v, 'ch%d' % walk_ch.get(k, 1)) for k, v in O['walk'].items()}
    O['st'] = {k: deep(v, 'ch%s' % (re.match(r'c(\d+)_', k).group(1) if re.match(r'c(\d+)_', k) else 1)) for k, v in O['st'].items()}
    # 마을 화면에서만 쓰는 그림(길·풀·물 무늬, 사계절 카드, 잔해, 룰렛·뽑기·앨범 아이콘)도 묶음 파일로
    O['map'] = {k: deep(v, 'ch%s' % m.group(1) if (m := re.search(r'(\d+)$', k)) else 'town') for k, v in O['map'].items()}
    O['deb'] = deep(O['deb'], 'town')
    if 'wheel' in O: O['wheel'] = deep(O['wheel'], 'town')
    # 이웃 얼굴(주문표·대화)도 플러그인에 넣지 않고 깃허브에서 불러옴 (플러그인 용량 줄이기)
    if URLMODE:
        for fk in ('animal', 'animalDot'):
            if fk in O: O[fk] = deep(O[fk], 'town')
    # 안 쓰는 옛 마을 배경은 플러그인에서 뺌
    T1 = {k: ('' if isinstance(v, str) and len(v) > 200 else v) for k, v in T1.items()}
    T2 = {k: ('' if isinstance(v, str) and len(v) > 200 else v) for k, v in T2.items()}
    # 이야기 일러스트 (앨범·이야기 장면)
    O['story'] = {}
    for f in ([] if os.environ.get('MC_NO_STORY') else sorted(os.listdir('story'))):
        if not f.endswith('.webp'): continue
        if ED == 'risu' and re.match(r'(t_)?ev\d+a\.webp$', f): continue  # 웹앱판 전용 이야기 그림
        if URLMODE:
            raw = open(os.path.join('story', f), 'rb').read()
            if re.match(r'ev(1[4-9]|[2-9]\d)\.webp$', f):  # 6장부터: 웹앱은 무손실 원본, 리스 플러그인용은 화질 95 (크기 그대로)
                import io
                from PIL import Image
                bb = io.BytesIO(); Image.open(io.BytesIO(raw)).save(bb, 'WEBP', quality=95, method=6); raw = bb.getvalue()
            O['story'][f[:-5]] = one(raw); continue
        n[0] += 1; t = '@%d' % n[0]
        groups.setdefault('story', []).append((t, open(os.path.join('story', f), 'rb').read()))
        O['story'][f[:-5]] = t
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.bin'): os.remove(os.path.join(OUT, f))
    # 웹리스 중계 서버가 큰 응답(약 2MB 이상)을 중간에 끊어서, 600KB 이하 조각으로 나눠 둠
    PART = 600 * 1024
    for g, items in sorted(groups.items()):
        parts, cur, sz = [], [], 0
        # 그림이 모두 그대로인 배포 묶음은 같은 파일로 다시 만듦
        have = dict(items); mine = {pn: its for pn, its in LOCK.items() if pn.split('-')[0] == g}; used = set(); keep = []
        for pn, its in mine.items():
            if all(t in have for t, _ in its): keep.append((pn, [(t, have[t]) for t, _ in its])); used |= {t for t, _ in its}
        items = [x for x in items if x[0] not in used]
        for t, b in items:
            if cur and sz + len(b) > PART: parts.append(cur); cur, sz = [], 0
            cur.append((t, b)); sz += len(b)
        if cur: parts.append(cur)
        n0 = max([int(pn.split('-')[1].split('.')[0]) for pn in mine] or [0])
        for pi, part, pn in [(int(pn.split('-')[1].split('.')[0]), p, pn) for pn, p in keep] + [(n0 + i, p, None) for i, p in enumerate(parts, 1)]:
            idx, off, body = [], 0, b''
            for t, b in part:
                mime = 'image/png' if b[:4] == b'\x89PNG' else 'image/webp'
                idx.append([t, mime, off, len(b)]); off += len(b); body += b
            head = json.dumps(idx, separators=(',', ':')).encode()
            data = b'MCB1' + len(head).to_bytes(4, 'little') + head + body
            name = '%s-%d.%s.bin' % (g, pi, hashlib.sha1(data).hexdigest()[:10])
            assert pn is None or pn == name, (pn, name)
            open(os.path.join(OUT, name), 'wb').write(data)
            EXT['%s-%d' % (g, pi)] = name
            print('ext', name, len(part), 'imgs', len(data) // 1024, 'KB', file=sys.stderr)

J = lambda d: json.dumps(pre(d), separators=(',', ':'))
HEAD = ''
if os.environ.get('MC_EXT') and os.environ.get('MC_EXT_URL'):
    # '~이름' → 깃허브 주소 (리스 플러그인 안에서는 파일 받기·저장이 막혀 있어도 그림 주소는 바로 띄울 수 있음)
    HEAD = ("const IMG_BASE = globalThis.__MC_IMG_BASE || 'https://raw.githubusercontent.com/shakeit08/risu-plugins/main/sweet_merge_cafe_img/f/';\n"
            "const __mcR = o => { if (typeof o === 'string') return o[0] === '~' ? IMG_BASE + o.slice(1) : o; if (Array.isArray(o)) return o.map(__mcR); if (o && typeof o === 'object') { for (const k in o) o[k] = __mcR(o[k]); } return o; };\n")
    J0 = J; J = lambda d: '__mcR(' + J0(d) + ')'
# 웹앱: 이웃 얼굴 그림은 따로 둔 파일(face.js)에서 읽음 (게임 파일 하나가 너무 커지지 않게 둘로 나눔)
OVR_JS = J(O)
if os.environ.get('MC_FACE_OUT'):
    FACE = {k: O.pop(k) for k in ('animal', 'animalDot') if k in O}
    open(os.environ['MC_FACE_OUT'], 'w').write('globalThis.__MC_FACE=' + J(FACE) + ';\n')
    OVR_JS = 'Object.assign(' + J(O) + ', globalThis.__MC_FACE)'
s = HEAD + open('art.js').read().replace('__OVR__', OVR_JS).replace('__PAINT__', J(P)).replace('__TOWNBG__', J(T1)).replace('__TOWNBG2__', J(T2)).replace('__STDIM__', open('stdim.json').read()).replace('__EXTFILES__', json.dumps(EXT))
sys.stdout.write(s)
