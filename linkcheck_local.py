#!/usr/bin/env python3
"""Run on your own computer (not a datacenter) to check external source links and Commons images.
Usage: python3 linkcheck_local.py editorial/topics.tsv"""
import sys,urllib.request,time
rows=[l.split('|') for l in open(sys.argv[1]).read().split('\n')[1:] if l]
for r in rows:
    for u in r[6].split(';'):
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 KnoxLoreLinkCheck'})
            c=urllib.request.urlopen(req,timeout=20).status
        except Exception as e: c=getattr(e,'code',str(e)[:40])
        print(r[0],c,u,flush=True); time.sleep(0.5)
