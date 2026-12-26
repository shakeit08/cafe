# 배포된 웹앱 그림 묶음을 기록해 둠 → 다음 빌드(embed.py)가 안 바뀐 묶음은 같은 파일 그대로 다시 써서, 사용자가 다시 받지 않게 함.
# 웹앱을 배포할 때마다 실행: python3 packlock.py /home/claude/webapp/img
import glob, hashlib, json, os, sys
L = {}
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.bin'))):
    b = open(p, 'rb').read(); hl = int.from_bytes(b[4:8], 'little'); o = 8 + hl
    L[os.path.basename(p)] = [[t, hashlib.sha1(b[o + a:o + a + n]).hexdigest()] for t, _, a, n in json.loads(b[8:o])]
json.dump(L, open('packlock.json', 'w'), separators=(',', ':')); print(len(L), 'packs')
