import re,json,sys
SRC={
 'fcc-trt4-2022':('trt4_2022_p','FCC','TRT-4 (RS)',2022,'Técnico Judiciário – Área Administrativa'),
 'fcc-manausprev-2021':('manausprev_2021_p','FCC','Manaus Previdência (Manausprev)',2021,'Técnico Previdenciário – Especialidade Administrativa'),
 'fcc-cremesp-2016':('cremesp_2016_p','FCC','CREMESP',2016,'Oficial Administrativo – Área Administrativa'),
 'fcc-trt4-2015':('trt4_2015_p','FCC','TRT-4 (RS)',2015,'Técnico Judiciário – Área Administrativa'),
 'fcc-inss-2012':('inss_2012_p','FCC','INSS',2012,'Técnico do Seguro Social'),
 'fcc-bb-2013':('bb_2013_p','FCC','Banco do Brasil',2013,'Escriturário'),
 'fcc-trt4-2011':('trt4_2011_p','FCC','TRT-4 (RS)',2011,'Técnico Judiciário – Área Administrativa'),
 'fcc-sabesp-2018':('sabesp_2018_p','FCC','SABESP',2018,'Técnico em Gestão 01'),
 'fcc-metro-2014-aa':('metro_2014_aa_p','FCC','Metrô-SP',2014,'Assistente Administrativo Júnior'),
 'fcc-metro-2014-sec':('metro_2014_sec_p','FCC','Metrô-SP',2014,'Assistente Administrativo Júnior (Secretaria)'),
 'vunesp-cetesb-2013':('cetesb_tecnico_administrativo','VUNESP','CETESB',2013,'Técnico Administrativo'),
 'fcc-metro-2014-almx':('metro_2014_almx_p','FCC','Metrô-SP',2014,'Oficial Logística Almoxarifado I'),
 'vunesp-cetesb-2013-rh':('cetesb_2013_rh','VUNESP','CETESB',2013,'Técnico Administrativo (Recursos Humanos/Administração)'),
 'vunesp-cetesb-2013-sec':('cetesb_2013_sec','VUNESP','CETESB',2013,'Técnico Administrativo (Secretária/o)'),
 'vunesp-cetesb-2013-esc':('cetesb_2013_esc','VUNESP','CETESB',2013,'Escriturário'),
 'vunesp-cetesb-2009':('cetesb_49','VUNESP','CETESB',2009,'Técnico Administrativo'),
}
NOISE=re.compile(r"^(<<PAGE \d+>>|Caderno de Prova.*|.*Conhecimentos (Gerais|B[áa]sicos|Espec[íi]ficos)\d+$|[A-Z0-9]{3,}-.*\d$|\d{1,2}$|www\..*|Rascunho|RASCUNHO|.*TIPO.?00\d.*|MODELO.*|\(cid:\d+\).*)$")
def clean_lines(txt):
    out=[]
    for l in txt.split('\n'):
        l=re.sub(r'^\s*_+\s*','',l.rstrip())
        l=re.sub(r'\s*_{3,}\s*$','',l)
        if not l.strip(): continue
        if NOISE.match(re.sub('«/?[ubis]»','',l).strip()): continue
        out.append(l)
    return out
OPT=re.compile(r'^\(([A-E])\)\s*(.*)$')
CLIT=r'(?:lo|la|los|las|se|me|te|lhe|lhes|nos|vos|o|a|os|as|ia|ão|á|ei|emos)\b'
def join(parts):
    out=''
    for p in parts:
        p=p.strip()
        if not p: continue
        if not out: out=p; continue
        m=re.search(r'(\w)(«/[ubis]»)?-(«/[ubis]»)?$',out)
        nxt=re.sub('^«[ubis]»','',p)
        if m and re.match(r'[a-zà-ú]',nxt):
            if re.match(CLIT,nxt): out=out+p
            else: out=re.sub(r'-(«/[ubis]»)?$',r'\1',out)+p
        else: out+=' '+p
    return out
def parse(key):
    fn=SRC[key][0]
    lines=clean_lines(open(f'txt2/{fn}.txt').read())
    # drop cover: start at first 'Atenção' or first '1.' / '01.'
    qs=[];expected=1;i=0;n=len(lines)
    support=None;support_range=None;section=None;sub=None
    heads=[]
    while i<n:
        # find next (A) line
        a=next((k for k in range(i,n) if OPT.match(lines[k].strip()) and OPT.match(lines[k].strip()).group(1)=='A'),None)
        if a is None: break
        pat=re.compile(rf'^0?{expected}\s?[.\-)]\s+(.*)$')
        cands=[k for k in range(i,a) if pat.match(lines[k].strip())]
        if not cands:
            # skip this (A) block
            i=a+1; continue
        s=cands[-1]
        pre=lines[i:s]
        # detect support text / section headers in pre
        for k,l in enumerate(pre):
            l=re.sub('«/?[ubis]»','',l+' '+(pre[k+1] if k+1<len(pre) else ''))
            m=re.search(r'(?:Trecho|Para responder|Aten[çc][ãa]o|Leia|Considere|Instru[çc][õo]es)[^\n]*quest[õo]es\s+de\s+n[úu]meros?\s+0?(\d+)\s+(?:a|e)\s+0?(\d+)',l,re.I)
            if m:
                rng=(int(m.group(1)),int(m.group(2)));txt='\n'.join(x.strip() for x in pre[k:])
                if support_range and support_range[0]<=rng[0] and rng[1]<=support_range[1] and rng!=support_range:
                    sub=(rng,txt)
                else:
                    support_range=rng;support=txt;sub=None
                break
        for l in pre:
            ls=re.sub('«/?[ubis]»','',l).strip()
            if re.match(r'^(L[ÍI]NGUA PORTUGUESA|Portugu[êe]s|MATEM[ÁA]TICA.*|Matem[áa]tica.*|Racioc[íi]nio.*|RACIOC[ÍI]NIO.*|No[çc][õo]es de .*|NO[ÇC][ÕO]ES DE .*|CONHECIMENTOS .*|Conhecimentos .*|Direito .*|DIREITO .*|Administra[çc][ãa]o.*|ADMINISTRA[ÇC][ÃA]O.*|Inform[áa]tica.*|INFORM[ÁA]TICA.*|Atualidades.*|ATUALIDADES.*|Legisla[çc][ãa]o.*|LEGISLA[ÇC][ÃA]O.*|Arquivologia.*|Ética.*|[ÉE]TICA.*|Regimento.*|Gest[ãa]o.*|Estat[íi]stica.*|Matem[áa]tica Financeira.*|Conhecimentos Banc[áa]rios.*|Seguridade.*|Tecnologia.*|Contabilidade.*|Atendimento.*|Redação Oficial.*|Raciocínio.*|Língua.*)$',ls) and len(ls)<90:
                section=ls
        # statement lines s..a-1
        stmt=[pat.match(lines[s].strip()).group(1)]+[x.strip() for x in lines[s+1:a]]
        stmt=[join(stmt)]
        # options
        opts={};cur=None;k=a
        while k<n:
            ls=lines[k].strip()
            m=OPT.match(ls)
            if m and (cur is None or ord(m.group(1))==ord(cur)+1):
                cur=m.group(1);opts[cur]=m.group(2);k+=1
                if cur=='E':
                    # continuation lines of E until next number/blank pattern
                    while k<n and not re.match(rf'^0?{expected+1}\s?[.\-)]\s',lines[k].strip()) and not re.search(r'Aten[çc][ãa]o|^[A-ZÁÉÍÓÚÇÃÕ ]{8,}$|^(«[ubis]»)?(Trecho |Leia |Para responder|para responder|Noções de|Nocoes de|Raciocínio|Conhecimentos|Língua|Matemática|MateMática|Informática|noÇÕes|conheciMentos|Lei De)',lines[k].strip()) and not OPT.match(lines[k].strip()) and len(opts['E'])<300 and not re.match(r'^\d+\s?[.\-)]\s',lines[k].strip()):
                        opts['E']=join([opts['E'],lines[k].strip()]);k+=1
                    break
                continue
            if cur and not m:
                opts[cur]=join([opts[cur],ls]);k+=1;continue
            break
        sup=support if support_range and support_range[0]<=expected<=support_range[1] else None
        if sup and sub and sub[0][0]<=expected<=sub[0][1]: sup=sup+'\n\n'+sub[1]
        qs.append({'n':expected,'section':section,'support':sup,'statement':' '.join(stmt),'options':opts})
        expected+=1;i=k
    return qs
if __name__=='__main__':
    allq={}
    for key in SRC:
        qs=parse(key)
        allq[key]=qs
        bad=[q['n'] for q in qs if len(q['options'])!=5]
        print(key,len(qs),'bad opts:',bad[:10])
    json.dump(allq,open('parsed.json','w'),ensure_ascii=False,indent=1)
