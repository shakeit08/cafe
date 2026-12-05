#!/usr/bin/env python3
"""그림 프롬프트 md(chN_prompts.md)를 체크리스트 웹 페이지로 만든다.
쓰는 법: python3 tools/prompt_page.py <md 파일> <저장 키> <나올 html> [끝난 것 목록 파일]
끝난 것 목록 파일: 한 줄에 하나씩, 블록 제목의 앞부분(예: "1-", "4. 방긋", "7-1"). 처음 열 때의 기본 체크 상태가 된다."""
import sys, json, re, html
md, key, out = sys.argv[1], sys.argv[2], sys.argv[3]
done = [l.strip() for l in open(sys.argv[4], encoding='utf-8')] if len(sys.argv) > 4 else []
done = [d for d in done if d]
L = open(md, encoding='utf-8').read().split('\n')
title = L[0].lstrip('# ').strip()
secs = []; cur = None; item = None; incode = False
for ln in L[1:]:
    if incode:
        if ln.strip() == '```': incode = False
        else: item['p'].append(ln)
        continue
    if ln.startswith('## '):
        cur = {'h': ln[3:].strip(), 'items': []}; secs.append(cur); item = None
    elif ln.startswith('### ') and cur is not None:
        h = ln[4:].strip(); m = re.match(r'^(.*?)\s*\((.*)\)\s*$', h)
        item = {'t': m.group(1) if m else h, 'n': [m.group(2)] if m else [], 'p': []}
        item['d'] = any(item['t'].startswith(d) for d in done)
        cur['items'].append(item)
    elif ln.strip() == '```' and item is not None: incode = True
    elif ln.strip() and item is not None and not item['p']: item['n'].append(ln.strip())
for s in secs:
    for it in s['items']: it['p'] = '\n'.join(it['p'])
data = json.dumps({'title': title, 'key': key, 'secs': secs}, ensure_ascii=False).replace('</', '<\\/')
PAGE = r'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#fbf7f1;--card:#fff;--ink:#3d2c26;--sub:#8a756c;--line:#eadfd3;--acc:#c9743f;--ok:#5d9a6b;--okbg:#eef6ee}
@media(prefers-color-scheme:dark){:root{--bg:#1f1a18;--card:#2a2320;--ink:#f1e7df;--sub:#b3a197;--line:#40352f;--acc:#f0a06a;--ok:#86c594;--okbg:#25302a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Noto Sans KR",sans-serif}
.top{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 14px}
.top h1{font-size:16px;margin:0 0 6px}.bar{height:8px;border-radius:4px;background:var(--line);overflow:hidden}.bar i{display:block;height:100%;background:var(--ok);width:0}
.row{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap}.cnt{font-size:13px;color:var(--sub);margin-right:auto;font-variant-numeric:tabular-nums}
button{font:inherit;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:8px;padding:7px 12px;cursor:pointer}
button.on{border-color:var(--acc);color:var(--acc)}button.copy{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}
main{max-width:860px;margin:0 auto;padding:10px 12px 60px}
h2{font-size:14px;color:var(--sub);margin:22px 4px 8px;font-weight:600}h2 b{color:var(--ink)}
.it{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:8px 0;overflow:hidden}
.hd{display:flex;align-items:center;gap:10px;padding:10px 12px}
.hd input{width:24px;height:24px;flex:none;accent-color:var(--ok)}
.hd .t{flex:1;min-width:0;font-weight:600;cursor:pointer;overflow-wrap:anywhere}
.it.done{background:var(--okbg)}.it.done .t{color:var(--sub);text-decoration:line-through;font-weight:400}
.bd{padding:0 12px 12px}.it.shut .bd{display:none}
.note{font-size:13px;color:var(--acc);margin:0 0 8px;overflow-wrap:anywhere}
pre{margin:0;padding:10px;background:var(--bg);border:1px solid var(--line);border-radius:8px;white-space:pre-wrap;overflow-wrap:anywhere;font:12.5px/1.5 ui-monospace,Menlo,Consolas,monospace;max-height:260px;overflow:auto}
body.hide .it.done,body.hide .sec.alldone{display:none}
.empty{color:var(--sub);text-align:center;padding:40px 0}
</style></head><body>
<div class="top"><h1 id="ttl"></h1><div class="bar"><i id="bar"></i></div>
<div class="row"><span class="cnt" id="cnt"></span><button id="hide">끝난 것 숨기기</button><button id="open">남은 것 펼치기</button></div></div>
<main id="main"></main>
<script id="d" type="application/json">__DATA__</script>
<script>
var D=JSON.parse(document.getElementById('d').textContent),K='pp_'+D.key,S={};
try{S=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
if(!S.c)S.c={};if(S.hide===undefined)S.hide=true;
var main=document.getElementById('main'),all=[];
document.getElementById('ttl').textContent=D.title;
D.secs.forEach(function(s){
  if(!s.items.length)return;
  var sec=document.createElement('div');sec.className='sec';
  var h=document.createElement('h2');h.textContent=s.h;sec.appendChild(h);
  s.items.forEach(function(it){
    var id=s.h.split(' ')[0]+'|'+it.t,done=(id in S.c)?S.c[id]:it.d;
    var el=document.createElement('div');el.className='it';
    var hd=document.createElement('div');hd.className='hd';
    var cb=document.createElement('input');cb.type='checkbox';cb.checked=done;cb.setAttribute('aria-label',it.t+' 완료');
    var t=document.createElement('div');t.className='t';t.textContent=it.t;
    var cp=document.createElement('button');cp.className='copy';cp.textContent='복사';
    hd.appendChild(cb);hd.appendChild(t);hd.appendChild(cp);
    var bd=document.createElement('div');bd.className='bd';
    it.n.forEach(function(n){var p=document.createElement('p');p.className='note';p.textContent='레퍼런스·메모: '+n.replace(/^레퍼런스[: ]*/,'');bd.appendChild(p)});
    var pre=document.createElement('pre');pre.textContent=it.p;bd.appendChild(pre);
    el.appendChild(hd);el.appendChild(bd);sec.appendChild(el);
    function set(v,first){el.classList.toggle('done',v);el.classList.toggle('shut',v);if(!first){S.c[id]=v;save();tally()}}
    set(done,true);
    cb.onchange=function(){set(cb.checked)};
    t.onclick=function(){el.classList.toggle('shut')};
    cp.onclick=function(){
      function ok(){cp.textContent='복사됨';setTimeout(function(){cp.textContent='복사'},1200)}
      function fb(){var ta=document.createElement('textarea');ta.value=it.p;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok()}catch(e){cp.textContent='복사 실패'}ta.remove()}
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(it.p).then(ok,fb);else fb();
    };
    all.push({el:el,cb:cb,sec:sec});
  });
  main.appendChild(sec);
});
var emp=document.createElement('div');emp.className='empty';emp.textContent='전부 끝났습니다.';main.appendChild(emp);
function tally(){
  var n=all.filter(function(a){return a.cb.checked}).length;
  document.getElementById('cnt').textContent='완료 '+n+' / '+all.length+' · 남은 것 '+(all.length-n);
  document.getElementById('bar').style.width=(100*n/all.length)+'%';
  Array.prototype.forEach.call(document.querySelectorAll('.sec'),function(s){s.classList.toggle('alldone',!s.querySelector('.it:not(.done)'))});
  emp.style.display=(n==all.length&&S.hide)?'':'none';
}
var hb=document.getElementById('hide');
function hide(){document.body.classList.toggle('hide',S.hide);hb.classList.toggle('on',S.hide);hb.textContent=S.hide?'끝난 것 보이기':'끝난 것 숨기기';tally()}
hb.onclick=function(){S.hide=!S.hide;save();hide()};
document.getElementById('open').onclick=function(){all.forEach(function(a){if(!a.cb.checked)a.el.classList.remove('shut')})};
hide();
</script></body></html>'''
open(out, 'w', encoding='utf-8').write(PAGE.replace('__TITLE__', html.escape(title)).replace('__DATA__', data))
print(sum(len(s['items']) for s in secs), 'blocks,', sum(it['d'] for s in secs for it in s['items']), 'done')
