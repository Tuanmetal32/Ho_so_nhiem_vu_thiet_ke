import zipfile,re,sys
src,dst,L1,L2=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
L3=sys.argv[5] if len(sys.argv)>5 else '276'
LCC=sys.argv[8] if len(sys.argv)>8 else '276'
CSP=sys.argv[9] if len(sys.argv)>9 else '20'
TSP=sys.argv[6] if len(sys.argv)>6 else '60'
THR=sys.argv[7] if len(sys.argv)>7 else '573'
zin=zipfile.ZipFile(src); x=zin.read('word/document.xml').decode('utf8')
x=re.sub(r'<w:highlight w:val="yellow"/>','',x)
def ptext(p): return ''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>',p))
def addppr(p, inner):
    m=re.match(r'(<w:p[ >][^>]*>)',p); head=m.group(1); rest=p[len(head):]
    if rest.startswith('<w:pPr>'):
        ps=re.match(r'<w:pPr>(<w:pStyle [^>]*/>)?',rest); pos=ps.end()
        return head+rest[:pos]+inner+rest[pos:]
    if rest.startswith('<w:pPr/>'): return head+'<w:pPr>'+inner+'</w:pPr>'+rest[len('<w:pPr/>'):]
    return head+'<w:pPr>'+inner+'</w:pPr>'+rest
def setline(s,L): return s.replace('w:line="276" w:lineRule="auto"','w:line="%s" w:lineRule="auto"'%L)
body=x.find('<w:body>')+8
# find "QUYẾT ĐỊNH:" paragraph
q=None
for m in re.finditer(r'<w:p[ >].*?</w:p>', x, re.S):
    if m.start()<body: continue
    if ptext(m.group(0)).strip()=='QUYẾT ĐỊNH:': q=m.start(); break
assert q
k=x.find('Chi phí Tư vấn thẩm tra'); ts=x.rfind('<w:tbl>',0,k); te=x.find('</w:tbl>',k)+8
A0=x[:q]
ci=A0.find('Căn cứ Luật')
ci=A0.rfind('<w:p',0,ci) if ci>0 else len(A0)
def cc_fix(p):
    t=''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>',p))
    if not t.startswith('Căn cứ'): return p
    p=p.replace('<w:spacing w:line="264" w:lineRule="auto"/>','<w:spacing w:before="%s" w:after="%s" w:line="%s" w:lineRule="auto"/>'%(CSP,CSP,LCC))
    p=p.replace('<w:spacing w:before="60" w:after="60" w:line="276" w:lineRule="auto"/>','<w:spacing w:before="%s" w:after="%s" w:line="%s" w:lineRule="auto"/>'%(CSP,CSP,LCC))
    return p
A=setline(A0[:ci],L1)+re.sub(r'<w:p[ >].*?</w:p>', lambda m: cc_fix(m.group(0)), A0[ci:], flags=re.S)
# remove empty paragraph(s) immediately before QUYẾT ĐỊNH: (page 1)
A=re.sub(r'(<w:p[ >][^>]*>(?:(?!</w:p>).)*</w:p>)\s*$', lambda m: '' if ptext(m.group(1))=='' and '<w:drawing' not in m.group(1) else m.group(0), A, flags=re.S)
qp_m=re.match(r'<w:p[ >].*?</w:p>', x[q:], re.S); qp=qp_m.group(0)
B_first=addppr(qp,'<w:pageBreakBefore/>')
B=B_first+setline(x[q+len(qp):ts],L2)
T=x[ts:te]
def center_first(row):
    m=re.search(r'<w:tc>.*?</w:tc>',row,re.S)
    if not m: return row
    cell=m.group(0).replace('<w:jc w:val="both"/>','<w:jc w:val="center"/>')
    return row[:m.start()]+cell+row[m.end():]
T=re.sub(r'<w:tr[ >].*?</w:tr>', lambda m: center_first(m.group(0)), T, flags=re.S)
T=re.sub(r'<w:trHeight w:val="\d+"/>', '<w:trHeight w:val="%s"/>'%THR, T)
T=T.replace('<w:spacing w:before="60" w:after="60"','<w:spacing w:before="%s" w:after="%s"'%(TSP,TSP))
C=x[te:]
def post_fix(p):
    t=ptext(p)
    if t.startswith('Điều 3.'): return addppr(p,'<w:pageBreakBefore/>')
    if t.startswith('Dự toán các chi phí') or t.startswith('Điều 2.'): return p.replace('<w:keepNext/>','')
    return p
mm=[m for m in re.finditer(r'<w:p[ >].*?</w:p>', C, re.S) if ptext(m.group(0)).startswith('Điều 3.')]
cut=mm[0].start() if mm else len(C)
C=setline(C[:cut],L2)+setline(C[cut:],L3)
C=re.sub(r'<w:p[ >].*?</w:p>', lambda m: post_fix(m.group(0)), C, flags=re.S)
x2=A+B+T+C
zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    zout.writestr(it, x2.encode('utf8') if it.filename=='word/document.xml' else zin.read(it.filename))
zout.close(); print('built')
