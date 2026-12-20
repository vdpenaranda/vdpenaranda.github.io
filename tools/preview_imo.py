#!/usr/bin/env python3
"""Bundles the IMO pages into self-contained preview files (fonts inlined, analytics removed).
Usage: python3 tools/preview_imo.py <label> [output-dir]"""
import re,base64,sys,os,tempfile
v=sys.argv[1]; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=(sys.argv[2] if len(sys.argv)>2 else tempfile.gettempdir()).rstrip('/')+'/'
fonts=open(R+'/assets/fonts.css').read()
fonts=re.sub(r'url\((fonts/[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(R+'/assets/'+m.group(1),'rb').read()).decode()+')',fonts)
css=fonts+open(R+'/assets/consent.css').read()+open(R+'/imo/imo.css').read()
E=f'IMO-preview-{v}-sara-duterte-verdict.html'; D=f'IMO-preview-{v}-desert-chant.html'; I=f'IMO-preview-{v}-index.html'; F=f'IMO-preview-{v}-frieren-episode-one.html'
for src,out in [('/imo/sara-duterte-verdict/index.html',E),('/imo/desert-chant/index.html',D),('/imo/index.html',I),('/imo/frieren-episode-one/index.html',F)]:
    s=open(R+src).read()
    s,n=re.subn(r'<link rel="stylesheet" href="/assets/fonts.css">\s*<link rel="stylesheet" href="/assets/consent.css">\s*<link rel="stylesheet" href="/imo/imo.css">','<style>'+css+'</style>',s); assert n==1
    s=re.sub(r'<script>/\* Analytics setup.*?</script>','',s,flags=re.S).replace('<script src="/assets/consent.js" defer></script>','')
    s=s.replace('href="/imo/sara-duterte-verdict/"','href="'+E+'"').replace('href="/imo/desert-chant/"','href="'+D+'"').replace('href="/imo/frieren-episode-one/"','href="'+F+'"').replace('href="/imo/"','href="'+I+'"')
    s=s.replace('<body class="imo">',f'<body class="imo"><div style="position:fixed;bottom:12px;right:12px;z-index:999;background:#ffff55;color:#17171c;border:2px solid #17171c;font:600 11px monospace;padding:4px 8px">PREVIEW {v} · not published</div>',1)
    open(O+out,'w').write(s)
print('Preview files:',O+E,O+D,O+I,O+F)
