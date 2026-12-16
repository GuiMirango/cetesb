import pdfplumber,sys,re
ITAL=False
def is_it(w): return ITAL and bool(re.search(r'Italic|Oblique',w.get('fontname',''))) and not re.search(r'Bold',w.get('fontname',''))
def is_bold(w): return bool(re.search(r'Bold|Black|Heavy|,B$|-B$|Semibold',w.get('fontname','')))
def ulines(page):
    return [(o['x0'],o['x1'],o['top']) for o in page.rects+page.lines if (o['bottom']-o['top'])<1.6 and 3<(o['x1']-o['x0'])<page.width*0.6]
FRAC=[0]
def fractions(words,segs):
    used=set();new=[];rest=[]
    for (x0,x1,y) in segs:
        if x1-x0>40: rest.append((x0,x1,y));continue
        num=[w for w in words if w['x0']>=x0-1.5 and w['x1']<=x1+1.5 and -3.5<=y-w["bottom"]<=5.0 and id(w) not in used]
        den=[w for w in words if w['x0']>=x0-1.5 and w['x1']<=x1+1.5 and -1.2<=w["top"]-y<=4.0 and id(w) not in used]
        if num and den and all(re.match(r'^[\d\-+−,.()²³xyzabnk]+$',w['text']) for w in num+den) and any(re.search(r'\d',w['text']) for w in num+den):
            n=' '.join(w['text'] for w in sorted(num,key=lambda w:w['x0'])); d=' '.join(w['text'] for w in sorted(den,key=lambda w:w['x0']))
            h=num[0]['bottom']-num[0]['top']
            new.append({'text':f'{n}/{d}','x0':x0,'x1':x1,'top':y-h*0.55,'bottom':y+h*0.45,'fontname':''})
            for w in num+den: used.add(id(w))
            FRAC[0]+=1
        else: rest.append((x0,x1,y))
    return [w for w in words if id(w) not in used]+new,rest
def build(words,segs):
    words,segs=fractions(words,segs)
    lines=[]
    for w in sorted(words,key=lambda w:(round(w['top']),w['x0'])):
        for L in lines:
            if abs(L[0]-w['top'])<3: L[1].append(w);break
        else: lines.append([w['top'],[w]])
    out=[]
    for top,ws in sorted(lines,key=lambda L:L[0]):
        ws.sort(key=lambda w:w['x0'])
        allb=all(is_bold(w) for w in ws)
        toks=[]
        for w in ws:
            u=any(w['x0']>=x0-2.5 and w['x1']<=x1+2.5 and -2.5<=y-w['bottom']<=3.0 for x0,x1,y in segs)
            lab=re.match(r'^(\(?[A-E]\)|\d{1,2}[.)]?)$',w['text'])
            b='' if lab else ('b' if (not allb and is_bold(w)) else ('i' if is_it(w) else ''))
            gap=bool(toks) and w['x0']-toks[-1][3]>1.0
            if toks and not gap and toks[-1][1]==u and toks[-1][2]==b:  # same-style glued piece
                toks[-1][0]+=w['text']; toks[-1][3]=w['x1']
            else: toks.append([w['text'],u,b,w['x1'],gap])
        s='';pu=False;pb=''
        for i,(t,u,b,x1,gap) in enumerate(toks):
            sep=' ' if (i and gap) else ''
            if pb and pb!=b: s+='«/'+pb+'»'
            if pu and not u: s+='«/u»'
            s+=sep
            if u and not pu: s+='«u»'
            if b and b!=pb: s+='«'+b+'»'
            s+=t; pu,pb=u,b
        if pb: s+='«/'+pb+'»'
        if pu: s+='«/u»'
        out.append(s)
    return '\n'.join(out)
import statistics
def supers(words):
    if not words: return words
    med=statistics.median(w['size'] for w in words)
    drop=set()
    for w in words:
        if w['size']>=0.8*med or len(w['text'])>4: continue
        base=[v for v in words if id(v) not in drop and v is not w and v['size']>=0.9*med and -0.6<=w['x0']-v['x1']<=2.5
              and v['bottom']-w['bottom']>1.2 and w['bottom']>v['top']]
        if not base: continue
        b=base[0]; t=w['text']
        if t in ('o','a','os','as') and re.search(r'\d$',b['text']):
            nxt=[v for v in words if 0<=v['x0']-w['x1']<=2.5 and abs(v['bottom']-b['bottom'])<1.5]
            t=('°' if t=='o' and nxt and nxt[0]['text'].startswith('C') else {'o':'º','a':'ª','os':'ºs','as':'ªs'}[t])
        elif re.match(r'^[\d\-−+nxyz]+$',t): t='«s»'+t+'«/s»'
        else: continue
        b['text']+=t; b['x1']=w['x1']; drop.add(id(w))
    return [w for w in words if id(w) not in drop]
def page_text(page):
    w=page.width;h=page.height;mid=w/2
    words=page.extract_words(x_tolerance=1.5,y_tolerance=3,extra_attrs=['fontname','size'])
    words=supers(words)
    body=[x for x in words if 40<x['top']<h-40]
    segs=ulines(page)
    ch=[c for c in page.chars if 50<c['top']<h-50 and c['text'].strip()]
    lines={}
    for c in ch: lines.setdefault(round(c['top']/3),[]).append(c)
    cross=sum(1 for L in lines.values() if any(c['x0']<mid+2 and c['x1']>mid-2 for c in L))
    if lines and cross/len(lines)>0.15: return [build(words,segs)]
    return [build([x for x in words if x['x1']<=mid+1],segs),build([x for x in words if x['x1']>mid+1],segs)]
def cols(path):
    out=[]
    with pdfplumber.open(path) as pdf:
        for pn,page in enumerate(pdf.pages):
            for t in page_text(page):
                t='\n'.join(l for l in t.split('\n') if not re.search(r'pcimarkpci|pciconcursos|^[A-Za-z0-9+/=:]{40,}$',l))
                out.append(f'<<PAGE {pn+1}>>\n'+t)
    return '\n'.join(out)
ITAL=bool(__import__('os').environ.get('ITAL'))
for p in sys.argv[1:]:
    open('txt2/'+p.split('/')[-1].replace('.pdf','.txt'),'w').write(cols(p)); print(p,'fractions',FRAC[0]); FRAC[0]=0
