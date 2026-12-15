import pandas as pd
import operator

fields = "AgeM AgeF IncomeM IncomeF EduM EduF JobM JobF HeightM HeightF Religion DateMth Success".split()
ops = {"=":operator.eq,"!=":operator.ne,">":operator.gt,"<":operator.lt,">=":operator.ge,"<=":operator.le}

def read(file):
    d = pd.read_excel(file, sheet_name="Data", keep_default_na=False)[fields]
    if d.empty or not d.Success.isin([0,1]).all() or d.eq("").any().any():
        raise ValueError("Expected complete records and binary outcomes")
    d["AgeGap"] = (d.AgeM-d.AgeF).abs()
    d["IncomeGap"] = (d.IncomeM-d.IncomeF).abs()
    d["DatingBand"] = pd.cut(d.DateMth,[-float("inf"),6,12,24,float("inf")],right=False,labels=["<6","6–<12","12–<24","24+"])
    d["BothUnder35"] = ((d.AgeM<35)&(d.AgeF<35)).map({True:"Yes",False:"No"})
    return d

def run(d,p):
    if set(p)!={"group","metric","filters"} or len(p["filters"])>5:
        raise ValueError
    g,m=p["group"],p["metric"]
    if g!="All" and g not in d.columns: raise ValueError
    for c,op,v in p["filters"]:
        if c not in d or op not in ops or not isinstance(v,(int,float,str)): raise ValueError
        if pd.api.types.is_numeric_dtype(d[c]): v=float(v)
        elif v not in d[c].unique() or op not in ("=","!="): raise ValueError
        d=d[ops[op](d[c],v)]
    if d.empty: raise ValueError
    a={"Pairs":("Success","size"),"Successful":("Success","sum"),"Rate %":("Success","mean")}
    if m!="Success":
        if m not in d or not pd.api.types.is_numeric_dtype(d[m]): raise ValueError
        a["Mean "+m]=(m,"mean")
    t=d.assign(All="Overall").groupby(g,observed=True).agg(**a)
    if len(t)>60: raise ValueError
    t["Rate %"]*=100
    return t.round(2)

def plan(d,q,key):
    from openai import OpenAI
    import json
    categories={c:list(map(str,d[c].unique())) for c in d if not pd.api.types.is_numeric_dtype(d[c])}
    prompt="""Return JSON only. Translate the question into exactly {"group":"All","metric":"Success","filters":[]} changing values as needed. One group column or All, metric Success for counts and success rates or one numeric column for additional mean. Filters AND list of [column,operator,value] using = != > < >= <=, categorical exact = or != only. Max 5 filters, 60 groups. Each row a couple. M male F female, income annual KRW, heights cm, DateMth months dating before marriage, gaps absolute, BothUnder35 both ages <35 vs rest. Success binary 1 successful. For unsupported requests, prediction, personality, urgency, missing fields or ambiguous intent return {"missing":"brief reason"}. Never invent results or proxy missing data. Columns """+str(list(d.columns))+" categories "+str(categories)
    r=OpenAI(api_key=key,max_retries=0,timeout=25).chat.completions.create(model="gpt-4o-mini",messages=[{"role":"system","content":prompt},{"role":"user","content":q}],response_format={"type":"json_object"},max_tokens=180)
    return json.loads(r.choices[0].message.content),r.usage.total_tokens
