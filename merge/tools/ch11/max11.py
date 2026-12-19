import json,subprocess,re,sys
s=json.loads(subprocess.check_output(['python3','-I','/home/claude/work/merge/tools/ch10/max10.py',sys.argv[1]]).decode())
src=open('/home/claude/work/merge/main.js').read()
a=src[src.index('const AREAS11'):src.index('const STREET_TALK11')]
full=len(sys.argv)<3
for k in re.findall(r"sp\('(\w+)'",a): s['decor'][k]=2 if full else 0
for k in re.findall(r"\{ k: '(\w+)', ch: 11",a):
    if full: s['areaDone'][k]=True
for k in re.findall(r"\['(\w+)', '[^']*', [.\d]+\]",a[a.index('const STREET11'):]): s['street']['c11_'+k]=3 if full else 0
if full: s['stBeat']['11']=99
print(json.dumps(s))
