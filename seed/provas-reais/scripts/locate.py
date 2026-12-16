import pdfplumber,re,json,sys
from PIL import Image
def locate(pdfpath,nmax):
    starts=[]
    with pdfplumber.open(pdfpath) as pdf:
        for pi,p in enumerate(pdf.pages):
            ws=p.extract_words(x_tolerance=1.5)
            mid=p.width/2
            for w in ws:
                m=re.match(r'^0?(\d{1,2})\.$',w['text'])
                if m and 1<=int(m.group(1))<=nmax:
                    col=0 if w['x0']<mid-20 else 1
                    # must be at left of its column
                    left=[v for v in ws if abs(v['top']-w['top'])<2 and v['x1']<w['x0'] and (v['x0']>=mid-20)==(col==1)]
                    if left: continue
                    starts.append(dict(n=int(m.group(1)),page=pi,col=col,top=w['top'],x0=w['x0'],W=p.width,H=p.height))
    # keep sequential
    seq=[];exp=1
    for s in sorted(starts,key=lambda s:(s['page'],s['col'],s['top'])):
        if s['n']==exp: seq.append(s);exp+=1
    return seq
def crops(pdfpath,nums,out,nmax=60,res=95):
    seq=locate(pdfpath,nmax); byn={s['n']:s for s in seq}
    imgs=[]
    with pdfplumber.open(pdfpath) as pdf:
        for n in nums:
            s=byn.get(n)
            if not s: print('notfound',n); continue
            p=pdf.pages[s['page']]
            nxt=byn.get(n+1)
            single= s['x0']<60 and False
            x0=max(0,s['x0']-8); 
            # column width: detect if full-width page (single column)
            words=p.extract_words()
            mid=p.width/2
            lines={}
            for c in p.chars:
                if 50<c['top']<p.height-50: lines.setdefault(round(c['top']/3),[]).append(c)
            cross=sum(1 for L in lines.values() if any(c['x0']<mid+2 and c['x1']>mid-2 for c in L))/max(1,len(lines))
            x1=p.width-10 if cross>0.15 else (mid+2 if s['col']==0 else p.width-10)
            bottom=nxt['top']-4 if nxt and nxt['page']==s['page'] and nxt['col']==s['col'] else p.height-35
            im=p.crop((x0,max(0,s['top']-4),x1,bottom)).to_image(resolution=res).original
            imgs.append(im)
    if not imgs: return
    W=max(i.width for i in imgs); H=sum(i.height+6 for i in imgs)
    sheet=Image.new('RGB',(W,H),'white'); y=0
    for i in imgs: sheet.paste(i,(0,y)); y+=i.height+6
    sheet.save(out)
if __name__=='__main__':
    crops(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3])
