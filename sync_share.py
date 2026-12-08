# -*- coding: utf-8 -*-
"""把 3D 小店最新 build 複製到分享資料夾，並在 <title> 後補上 og/twitter 縮圖 meta。
用法: python sync_share.py [cover版本號]
"""
import sys, pathlib, re
here = pathlib.Path(__file__).parent
src = here.parent / "榛品食光-3D小店" / "index.html"
ver = sys.argv[1] if len(sys.argv) > 1 else "1"
base = "https://alicebibo.github.io/blissfood-3d/"
title = "榛品食光 · 古早味灶咖"
desc = "媽媽的手藝 · 古早味灶咖｜年節預購 古早味油飯 × 手工雞捲"
img = f"{base}cover.jpg?v={ver}"
meta = f'''
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{base}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">'''
html = src.read_text(encoding="utf-8")
html = re.sub(r'\n<meta (name="description"|property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', '', html)
html, n = re.subn(r'(</title>)', r'\1' + meta.replace('\\', '\\\\'), html, count=1)
assert n == 1, "找不到 </title>"
(here / "index.html").write_text(html, encoding="utf-8")
print("OK index.html", len(html) // 1024, "KB, cover v", ver)
