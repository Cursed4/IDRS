"""Changed text blocks of a published page between consecutive commits (quotes and minus signs normalised).
Give commit ids after the slug to print only those commits. LIM=<n> sets how much of each block is printed.

    LIM=900 python3 tools/page_text_history.py companies asml acc07b7
"""
import subprocess, sys, re, html, difflib
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
def text_blocks(doc):
    doc=re.sub(r'<script.*?</script>','',doc,flags=re.S)
    doc=re.sub(r'<svg.*?</svg>','',doc,flags=re.S)
    # main content only
    m=re.search(r'<main.*?</main>',doc,flags=re.S); doc=m.group(0) if m else doc
    doc=re.sub(r'<aside.*?</aside>','',doc,flags=re.S)
    parts=re.split(r'</?(?:p|h1|h2|h3|li|td|th|figcaption|dd|dt|div)[^>]*>',doc)
    out=[]
    for p in parts:
        t=html.unescape(re.sub(r'<[^>]+>','',p)); t=re.sub(r'\s+',' ',t).strip()
        for a,b2 in (('’',"'"),('‘',"'"),('“','"'),('”','"'),('−','-'),('\u2009',' '),('\u00a0',' '),('\u202f',' ')): t=t.replace(a,b2)
        if len(t)>3: out.append(t)
    return out
import os
LIM=int(os.environ.get('LIM','700'))
kind,slug=sys.argv[1],sys.argv[2]
path=f'docs/{kind}/{slug}/index.html'
commits=git('log','--reverse','--format=%h %cs %s','--',path).splitlines()
prev=None
for c in commits:
    h=c.split()[0]
    doc=git('show',f'{h}:{path}')
    b=text_blocks(doc)
    if prev is not None:
        sm=difflib.SequenceMatcher(None,prev,b,autojunk=False)
        ch=[op for op in sm.get_opcodes() if op[0]!='equal']
        print(f'\n######## {c[:150]}  ({len(ch)} changed blocks)')
        if len(sys.argv)>3 and h not in sys.argv[3:]: prev=b; continue
        for tag,i1,i2,j1,j2 in ch:
            for x in prev[i1:i2]:
                if 'Revision history' in x or x.startswith(('1','2'))and 'December 2026:' in x[:30]: pass
                print('  - ',x[:LIM])
            for x in b[j1:j2]: print('  + ',x[:LIM])
    else: print('######## FIRST',c[:150])
    prev=b
