import json,subprocess,re,sys
s=json.loads(subprocess.check_output(['python3','-I','/home/claude/work/merge/tools/ch8/max8.py',sys.argv[1]]).decode())
src=open('/home/claude/work/merge/main.js').read()
a=src[src.index('const AREAS9'):src.index('const STREET_TALK9')]
full=len(sys.argv)<3
for k in re.findall(r"sp\('(\w+)'",a): s['decor'][k]=2 if full else 0
for k in re.findall(r"\{ k: '(\w+)', ch: 9",a):
    if full: s['areaDone'][k]=True
for k in re.findall(r"\['(\w+)', '[^']*', [.\d]+\]",a[a.index('const STREET9'):]): s['street']['c9_'+k]=3 if full else 0
if full: s['stBeat']['9']=99
print(json.dumps(s))
