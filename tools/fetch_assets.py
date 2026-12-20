#!/usr/bin/env python3
"""Download every image the site uses from the live WordPress.com site into assets/img (originals, untouched)."""
import os, re, sys, urllib.request
sys.argv = [sys.argv[0]]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build.py")).read()
IMG = eval(re.search(r"IMG = (\{.*?\n\})", src, re.S).group(1))
UP = "https://anacortesablehousing.org/wp-content/uploads/"
dest = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
os.makedirs(dest, exist_ok=True)
for key, (path, name) in IMG.items():
    target = os.path.join(dest, name)
    try:
        urllib.request.urlretrieve(UP + path, target); print("ok  ", name)
    except Exception as e:
        print("FAIL", name, e)
