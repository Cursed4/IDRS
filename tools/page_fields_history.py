"""What a published page said at each commit: title, standfirst and the four-part argument strip, printed
whenever one changes. Used to fill ops/corrections.csv (run 70) and useful for the track record (every disproof
test as first published). Needs full history: run `git fetch --unshallow origin main` in a fresh clone first.

    python3 tools/page_fields_history.py analyses dollar-and-em-currencies
"""
import subprocess, sys, re, html
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
def norm(t):
    t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\s+',' ',t).strip()
    for a,b in (('’',"'"),('‘',"'"),('“','"'),('”','"'),('−','-'),('\u2009',' '),('\u00a0',' '),('\u202f',' ')): t=t.replace(a,b)
    return t
def fields(doc):
    f={}
    m=re.search(r'<h1>(.*?)</h1>',doc,re.S); f['title']=norm(m.group(1)) if m else ''
    m=re.search(r'<p class="standfirst">(.*?)</p>',doc,re.S); f['standfirst']=norm(m.group(1)) if m else ''
    m=re.search(r'<div class="position".*?</div>\s*</div>',doc,re.S)
    pos=re.search(r'<div class="position"(.*?)(?=<div class="more"|<section|<h2)',doc,re.S)
    if pos:
        for h,body in re.findall(r'<h3>(.*?)</h3>(.*?)(?=<h3>|$)',pos.group(1),re.S):
            f[norm(h)]=norm(body)
    return f
kind,slug=sys.argv[1],sys.argv[2]
path=f'docs/{kind}/{slug}/index.html'
prev={}
for c in git('log','--reverse','--format=%h %cs %s','--',path).splitlines():
    h=c.split()[0]; f=fields(git('show',f'{h}:{path}'))
    ch={k:v for k,v in f.items() if prev.get(k)!=v}
    if ch:
        print(f'\n#### {c[:110]}')
        for k,v in ch.items(): print(f'  [{k}] {v}')
    prev=f
