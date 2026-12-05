import json,subprocess,re,sys
s=json.loads(subprocess.check_output(['python3','-I','/home/claude/work/merge/tools/ch9/max9.py',sys.argv[1]]).decode())
src=open('/home/claude/work/merge/main.js').read()
a=src[src.index('const AREAS10'):src.index('const STREET_TALK10')]
full=len(sys.argv)<3
for k in re.findall(r"sp\('(\w+)'",a): s['decor'][k]=2 if full else 0
for k in re.findall(r"\{ k: '(\w+)', ch: 10",a):
    if full: s['areaDone'][k]=True
for k in re.findall(r"\['(\w+)', '[^']*', [.\d]+\]",a[a.index('const STREET10'):]): s['street']['c10_'+k]=3 if full else 0
if full: s['stBeat']['10']=99
print(json.dumps(s))
