# 시작 화면에 쓰는 글자만 주아체에서 뽑아 작은 글꼴 파일로 만듦
import re, sys, os
from fontTools import subset
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app_index.html'), encoding='utf-8').read()
m = re.search(r'<div id="start">.*?</div>\s*</div>\s*</div>\s*</div>', src, re.S)
txt = re.sub(r'<[^>]+>', '', src[src.find('<div id="start">'):src.find('<script>', src.find('<div id="start">'))])
js = src[src.find('// 시작 화면'):]
txt += ''.join(re.findall(r"'([^']*)'", js)) + '0123456789MB/…ABCDEFGHIJKLMNOPQRSTUVWXYZ-'
chars = ''.join(sorted(set(c for c in txt if not c.isspace())))
font = '/home/claude/font/Jua.ttf'
opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']
f = subset.load_font(font, opt); s = subset.Subsetter(opt); s.populate(text=chars); s.subset(f)
subset.save_font(f, sys.argv[1], opt)
print('start font', len(chars), 'chars', os.path.getsize(sys.argv[1]), 'bytes')
