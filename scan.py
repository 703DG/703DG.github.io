# -*- coding: utf-8 -*-
"""扫描 media 文件夹，生成 works.json 作品清单。"""
import os, json, sys

try:
    sys.stdout.reconfigure(errors='replace')
    sys.stderr.reconfigure(errors='replace')
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(ROOT, 'media')

PHOTO_EXT = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp'}
VIDEO_EXT = {'.mp4', '.webm', '.mov', '.m4v', '.avi'}

works = []
for kind in ('photos', 'videos'):
    base = os.path.join(MEDIA, kind)
    if not os.path.isdir(base):
        continue
    for root, dirs, files in os.walk(base):
        for fname in files:
            ext = os.path.splitext(fname)[1].lower()
            if kind == 'photos' and ext not in PHOTO_EXT:
                continue
            if kind == 'videos' and ext not in VIDEO_EXT:
                continue
            full = os.path.join(root, fname)
            rel_dir = os.path.relpath(root, base)
            if rel_dir == '.':
                category = '未分类'
            else:
                category = rel_dir.split(os.sep)[0]
            src = os.path.relpath(full, ROOT).replace('\\', '/')
            works.append({
                'type': 'photo' if kind == 'photos' else 'video',
                'category': category,
                'title': os.path.splitext(fname)[0],
                'src': src,
            })

works.sort(key=lambda w: (w['category'], w['type'], w['title']))

out = os.path.join(ROOT, 'works.js')
payload = 'window.__WORKS__ = ' + json.dumps({'works': works}, ensure_ascii=True) + ';'
with open(out, 'w', encoding='utf-8') as fp:
    fp.write(payload)

n_photo = sum(1 for w in works if w['type'] == 'photo')
n_video = sum(1 for w in works if w['type'] == 'video')

print('扫描完成')
print('  照片 %d 张' % n_photo)
print('  视频 %d 条' % n_video)
print('  合计 %d 件' % len(works))
cats = sorted(set(w['category'] for w in works))
print('  分类：' + ('、'.join(cats) if cats else '（无）'))
print('已写入 works.js。双击 index.html 预览。')