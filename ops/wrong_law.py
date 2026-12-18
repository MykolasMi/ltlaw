import json,sys,re,sqlite3,collections,gzip,os
sys.stdout.reconfigure(encoding="utf-8"); sys.path[:0]=[".","ops"]
import triage as T
C="E:/ltlaw/register-2026-12-15"; db=sqlite3.connect("file:"+C+"/index.sqlite?mode=ro",uri=True)
L=[]
for r in ("v3-dev","v3-test1","v3-test2"):
    for x in open(f"E:/ltlaw/runs/{r}/findings.jsonl",encoding="utf-8"):
        f=json.loads(x)
        if f["status"]=="law_not_in_force": f["run"]=r; L.append(f)
need=collections.defaultdict(dict)
for d in {f["doc"] for f in L}:
    r=db.execute("select shard,line from suv where dokumento_id=? and galioja_iki is null and text_len>50 order by galioja_nuo desc",(d,)).fetchone(); t="Suvestine"
    if not r: r,t=db.execute("select shard,line from dok where dokumento_id=?",(d,)).fetchone(),"Dokumentas"
    need[(t,r[0])][r[1]]=d
txt={}
for (t,s),ls in need.items():
    with gzip.open(os.path.join(C,t,s),"rt",encoding="utf-8") as g:
        for i,l in enumerate(g):
            if i in ls: txt[ls[i]]=json.loads(l).get("tekstas_lt") or ""
            if i>=max(ls): break
G="[-–‑]"; zin=re.compile(r"(?:Žin|Valstybės žinios)\W{0,6}((?:19|20)\d\d)\W{1,6}Nr"); nr=re.compile(r"Nr\.?\s*((?:X|V|I)[IVX]*"+G+r"\d+)")
bad=collections.defaultdict(dict); ok=no=0
for f in L:
    t=re.sub(r"\s+"," ",txt.get(f["doc"],"")); n=re.sub(r"^Lietuvos Respublikos ","",f["target_law"]).lower(); n=re.sub(r"(as|is|us|ys)$","",n); ry=(f.get("repealed_from") or "9999")
    own=re.sub(G,"-",(db.execute("select atv_dok_nr from dok where dokumento_id=?",(f["target_doc"],)).fetchone() or [""])[0] or ""); hits=[m.end() for m in re.finditer(re.escape(n),t.lower())]
    sig=None; seen=False
    for h in hits:
        w=t[h:h+160]; z=zin.search(w); k=nr.search(w)
        if z: seen=True; sig=("published",z.group(1),w[:110]) if int(z.group(1))>int(ry[:4]) or (z.group(1)==ry[:4] and int(ry[:4])<2005) else sig
        if k and own and re.sub(G,"-",k.group(1))!=own: seen=True; sig=sig or ("number",k.group(1)+" vs "+own,w[:110])
    if sig: bad[(f["target_law"][20:75],ry)][f["doc"]]=(sig,T.act_group(f)[1],f["run"])
    elif seen: ok+=1
    else: no+=1
print("findings",len(L),"| gazette or number agrees",ok,"| nothing to compare",no,"| points to another law: acts",len({d for v in bad.values() for d in v}))
print(collections.Counter((x[2],x[1]) for v in bad.values() for x in v.values()))
for k,v in sorted(bad.items(),key=lambda x:-len(x[1]))[:16]: e=next(iter(v.items())); print(len(v),k,"|",e[0],e[1][0][:2],e[1][0][2][:100])
json.dump([dict(law=k[0],repealed=k[1],doc=d,sign=x[0],group=x[1],run=x[2]) for k,v in bad.items() for d,x in v.items()],open("out/v11/wrong-law-suspects.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
