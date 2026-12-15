import streamlit as st
from engine import read, run, plan

st.set_page_config(page_title="Twofold | CEO",page_icon="💞",layout="wide")
import base64


ring="""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220">
<defs><linearGradient id="gold" x2="1" y2=".7"><stop stop-color="#984851"/><stop offset=".3" stop-color="#ffc7a0"/><stop offset=".52" stop-color="#b76e79"/><stop offset=".72" stop-color="#ffe1c6"/><stop offset="1" stop-color="#ad565e"/></linearGradient>
<path id="star" d="M0 -15 Q1 -1 11 0 Q1 1 0 15 Q-1 1 -11 0 Q-1 -1 0 -15" fill="#ba7779"/></defs>
<circle cx="174" cy="114" r="100" fill="#fae5df"/>
<circle cx="174" cy="114" r="92" fill="none" stroke="#fff9f5" stroke-width="2"/>
<g transform="rotate(23 173 116)">
<ellipse cx="173" cy="137" rx="61" ry="64" stroke="url(#gold)" stroke-width="13" fill="none"/>
<ellipse cx="173" cy="137" rx="64" ry="67" stroke="#fff0d8" stroke-width="2" fill="none"/>
<path d="M135 51 L151 31 H195 L211 51 L173 91 Z" fill="#fffaf9" stroke="#b76e79" stroke-width="2"/>
<path d="M135 51 H211 L189 51 173 91 157 51 173 31 189 51 195 31 M151 31 L157 51" fill="#f5cbd0" stroke="#bc7780" stroke-width="1.6"/>
<path d="M135 51 L157 51 173 91Z" fill="#e6a7b1"/><path d="M189 51 H211 L173 91Z" fill="#f4d5d7"/>
</g><use href="#star" x="83" y="70"/><use href="#star" x="261" y="145"/><use href="#star" x="264" y="48"/><use href="#star" x="102" y="164"/>
<g fill="#bd7880"><circle cx="105" cy="44" r="3"/><circle cx="244" cy="173" r="3"/><circle cx="283" cy="116" r="2"/></g></svg>"""
art=base64.b64encode(ring.encode()).decode()
st.html("""<style>
.stApp,[data-testid=stHeader], [data-testid=stMain]{background:#fff9f5;color:#482d35;color-scheme:light}
[data-testid=stSidebar]{background:#f9e9e5;color:#482d35}
.stApp p,.stApp label,.stApp li,.stApp input,.stApp [data-baseweb=select] {font-size:18px!important;line-height:1.55;color:#482d35!important}
.stApp [data-testid=stCaptionContainer] p{font-size:16px!important;color:#70454f!important}
.stApp h1,.stApp h2,.stApp h3{font-family:Georgia,serif!important;color:#482d35!important}
.stApp h3{font-size:clamp(24px,2vw,31px)!important}
.stApp [data-testid=stMetric],.stApp [data-testid=stForm],.stApp [data-testid=stFileUploaderDropzone],.stApp details,.stApp [data-baseweb=input],.stApp [data-baseweb=select]>div,.stApp [data-baseweb=base-input],.stApp input{background:#fffdfb!important;color:#482d35!important;border-color:#dbafb4!important}
.stApp [data-testid=stMetric]{border:1px solid;padding:18px;border-radius:18px}
.stApp [data-testid=stMetricValue]{font: bold 36px Georgia;color:#913f53}
.stApp [data-testid=stAlertContainer]{background:#fae9e5!important;border:1px solid #ebc9c7;color:#713847}
.stApp button[kind=secondary],.stApp [data-testid=stFormSubmitButton] button{background:#fff1ee!important;color:#642c3c!important;border:1px solid #cf939c;border-radius:13px;padding:9px 17px}
.stApp [data-testid=stFormSubmitButton] button,.stApp button[kind=secondary]:hover{background:#914358!important}
.stApp [data-testid=stFormSubmitButton] button p,.stApp button[kind=secondary]:hover p{color:white!important}
.stApp [data-testid=stHeader] button,.stApp [data-testid=stSidebar] button,.stApp summary,.stApp [data-testid=stText],.stApp [data-testid=stFileUploaderDropzone] small{color:#642e40!important}
.stApp [role=tab] p{font-weight:600}
.stApp [role=tab][aria-selected=true] p{color:#923d55!important}
.rosehero{background:url(data:image/svg+xml;base64,ART) right 3% center / auto 97% no-repeat,linear-gradient(115deg,#f8dedc,#fff2eb);border-radius:24px;padding:32px 32% 32px 5%;border:1px solid #efd1cf}
.rosehero strong{font: bold clamp(40px,5vw,70px) Georgia;color:#642e40;display:block}
.rosehero span{font:600 15px sans-serif;color:#90495b;letter-spacing:3px}
.rosewrap{overflow:auto;border:1px solid #e6c6c4;border-radius:15px;background:#fff9f5}
.rosewrap table{width:100%;border-collapse:collapse;font:18px/1.45 sans-serif!important;color:#482d35!important}
.rosewrap :is(th,td){font-size:18px!important;text-align:right;padding:12px 16px!important;border:0!important;white-space:nowrap;background:#fffbf8!important;color:#482d35!important}
.rosewrap tbody tr:nth-child(even) :is(th,td){background:#fbeae7!important}
.rosewrap thead th{background:#ecc4c5!important;color:#542635!important;text-align:right!important}
.rosewrap tr>:first-child{text-align:left!important}
.rosewrap tbody tr:hover :is(th,td){background:#f5d9d8!important}
@media(max-width:650px){.rosehero{background-size:40% auto,cover;padding:22px 35% 22px 5%}.rosehero span{font-size:12px;letter-spacing:1px}}
</style><div class="rosehero"><span>CEO BRIEFING &nbsp; / &nbsp; MATCH INSIGHTS</span><strong>Twofold</strong></div>""".replace("ART",art))

def rose_table(result):
    view=result.copy()
    view.index.name={"JobF":"Female occupation","Success":"Outcome","BothUnder35":"Both under 35","DatingBand":"Dating months"}.get(view.index.name,view.index.name or "Group")
    for name in view.columns:
        view[name]=view[name].map(lambda val: f"{val:,.0f}" if name in ("Pairs","Successful") else f"{val:,.2f}")
    table=view.reset_index().to_html(index=False,escape=True,border=0)
    st.html('<div class="rosewrap">'+table+'</div>')

f=st.sidebar.file_uploader("Upload Marriage_Data.xlsx",type="xlsx")
if not f:
    st.info("Open the sidebar and upload the original workbook to begin.")
    st.stop()
@st.cache_data(show_spinner=False,ttl=600)
def load_data(data):
    import io
    return read(io.BytesIO(data))
try: data=load_data(f.getvalue())
except Exception:
    st.error("Check the Data sheet, 13 original columns and complete binary outcomes.")
    st.stop()
segment=st.sidebar.selectbox("Both partners under 35?",["All","Yes","No"])
d=data if segment=="All" else data[data.BothUnder35==segment]
if d.empty: st.stop()
st.caption(f"Course workbook · Both under 35: {segment} · One row per couple. The workbook includes revised occupations and incomes.")
for col,label,v in zip(st.columns(4),["Couples","Successful","Success rate","Mean dating time"],[f"{len(d):,}",f"{d.Success.sum():,}",f"{d.Success.mean():.1%}",f"{d.DateMth.mean():.1f} mo"]):
    col.metric(label,v)
a,b=st.columns(2)
for col,g,title,color in [(a,"DatingBand","Success by months dating","#B76E79"),(b,"Religion","Success by religious affiliation","#925263")]:
    with col:
        st.subheader(title)
        t=run(d,dict(group=g,metric="Success",filters=[]))
        import altair as alt
        chart=alt.Chart(t.reset_index()).mark_bar(color=color,cornerRadiusTopLeft=7,cornerRadiusTopRight=7).encode(
            x=alt.X(g+":N",sort=None,title=None,axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Rate %:Q",title="Success (%)",scale=alt.Scale(domain=[0,100])),
            tooltip=[g,"Pairs","Successful","Rate %"]).properties(height=220,background="#fff9f5").configure_axis(
            labelFontSize=16,titleFontSize=16,labelColor="#482d35",titleColor="#482d35",gridColor="#ead6d3",domainColor="#d5a8ae",tickColor="#d5a8ae").configure_view(stroke=None)
        st.altair_chart(chart,theme=None,width="stretch")
        st.caption(" · ".join(f"{i}  {r['Rate %']:.1f}% (n={int(r.Pairs)})" for i,r in t.iterrows()))
s=d[d.Success==1]
if len(s):
    st.info(f"👫  Successful couples · average ages {s.AgeF.mean():.1f} (woman) and {s.AgeM.mean():.1f} (man) · {s.DateMth.mean():.1f} months dating. Illustration only.")
st.caption("None = neither affiliated. Success = records marked 1 ÷ couples. Dating time is retrospective. Associations cannot establish causes.")
ask,lab=st.tabs(["♥  Ask Twofold","♡  Conversation lab"])
with ask:
    import re
    def local_plan(question):
        words=" ".join(re.findall(r"[a-z0-9]+",question.lower()))
        if any(w in words.split() for w in ["personality","urgency","mbti"]):
            return {"missing":"The workbook has no personality or urgency measurements. Collect voluntary responses from both partners and link them to later outcomes before testing compatibility."}
        if re.fullmatch(r"(?:what is the |show (?:me )?(?:the )?)?(?:marriage )?success rates? (?:for each|by|across) (?:female|women s|women) (?:occupations?|jobs?|professions?)",words) or words=="which female occupations have the highest marriage success rates and which occupational groups should we prioritize for customer acquisition":
            return dict(group="JobF",metric="Success",filters=[])
        if re.fullmatch(r"(?:how does the |compare (?:the )?|what is the )?(?:average|mean) age (?:gap|difference)(?: between partners)?(?: compare)? (?:in|for|by|between) (?:successful (?:and|vs|versus) unsuccessful (?:marriages|couples)|success|outcome)",words):
            return dict(group="Success",metric="AgeGap",filters=[])
        if ("income" in words and re.search(r"\b(gaps?|differences?|similar|different|disparities)\b",words)
                and re.search(r"\b(success|successful|succeed|prioritize)\b",words)
                and not re.search(r"\d|\b(age|religion|job|education|dating|under|over|women|men|average|median)\b",words)):
            return dict(group="IncomeBand",metric="Success",filters=[])
        if re.search(r"([0-9]|income|gender|men|women|job|education|religion|average|median|age gap)",words.replace("under 35","").replace("bothunder35","")):
            return None
        if "under 35" in words or "bothunder35" in words:
            if not any(x in words for x in ["rest","remaining","other","versus"," vs "]): return None
            g="BothUnder35"
        elif any(x in words for x in ["dating duration","dating band","datingband","months dating","months of dating","dating time","how long"]) and "success" in words:
            g="DatingBand"
        else:
            return None
        return dict(group=g,metric="Success",filters=[])

    st.write("Choose a workbook question or type your own. The three examples run without an API key.")
    quick=None
    for example in ["How does marriage success vary by dating duration?", "Compare couples where both partners are under 35 with the remaining couples.", "Does personality compatibility influence marriage success?"]:
        if st.button(example):
            quick=example
    key=st.sidebar.text_input("OpenAI API key",type="password")
    state=st.session_state
    state.setdefault("calls",0)
    st.sidebar.caption(f"{state.calls}/10 attempts this session · refresh resets this limit. Only the question and schema with category names go to OpenAI. Omit personal details.")
    with st.form("ask"):
        q=st.text_input("What would you like to investigate?",max_chars=350)
        send=st.form_submit_button("Analyze ♥",type="primary")
    if quick:
        q,send=quick,True
    if send and q.strip():
        local=local_plan(q)
        if not local and (not key.strip() or state.calls>=10):
            st.warning("For custom questions enter an OpenAI API key in the sidebar." if not key.strip() else "Session limit reached. The workbook buttons still work.")
        else:

            p=None
            try:
                if local:
                    p,tokens=local,0
                    st.caption("Workbook analysis · no API call")
                else:
                    state.calls+=1
                    p,tokens=plan(d,q,key.strip())
                st.caption(f"{tokens} tokens · Check the interpretation below before acting.")
                if "missing" in p:
                    st.warning("Insufficient data")
                    st.text(str(p["missing"]))
                else:
                    source=d
                    if p["group"]=="IncomeBand":
                        cutoff=data.IncomeGap.median()
                        source=d.assign(IncomeBand=d.IncomeGap.le(cutoff).map({True:"Smaller gap",False:"Larger gap"}))
                        st.subheader("Does earning a similar amount matter?")
                        st.caption(f"Absolute difference between annual incomes in KRW. Smaller gaps are at or below the full workbook median of ₩{cutoff:,.0f}. Larger gaps are above it. The sidebar filter applies to the results.")
                    if p["group"]=="BothUnder35":
                        source=data
                        st.caption("Comparison uses all couples regardless of the sidebar age filter. No means at least one partner was 35 or older.")
                    if p.get("filters")==[] and p.get("group") in source.columns and source[p["group"]].nunique()>60:
                        st.warning("More than 60 groups. Choose a broader category such as DatingBand.")
                        st.stop()
                    result=run(source,p)
                    if p["group"]=="JobF" and p["metric"]=="Success":
                        result=result.sort_values("Rate %",ascending=False)
                        st.write("Female occupation · ranked by observed success. Check group sizes and test acquisition cost and retention before targeting a profession.")
                    if p["group"]=="IncomeBand":
                        result=result.rename_axis("Annual income gap").sort_index(ascending=False)
                        rose_table(result)
                        st.caption("Success rate = successful couples divided by all couples in each group × 100.")
                        if len(result)==2:
                            diff=result.loc["Smaller gap","Rate %"]-result.loc["Larger gap","Rate %"]
                            leader="Smaller" if diff>0 else "Larger"
                            st.write(f"{leader} gaps have a {abs(diff):.2f} percentage point advantage in the displayed rates." if diff else "The displayed rates are equal.")
                            st.write("Keep income similarity optional. Compare couples of similar ages and combined incomes before changing matching rules. The course workbook uses revised pay figures and cannot establish cause.")
                        else:
                            st.warning("Only one group remains. Set the age filter to All.")
                        continue_render=False
                    elif p["group"]=="Success" and p["metric"]=="AgeGap":
                        result=result[["Pairs","Mean AgeGap"]].rename(index={0:"Unsuccessful",1:"Successful"},columns={"Mean AgeGap":"Mean absolute age gap (years)"})
                        rose_table(result)
                        st.write("For each couple, take the absolute difference in ages. Average those differences separately for each outcome.")
                        if len(result)==2:
                            delta=abs(result.iloc[0,1]-result.iloc[1,1])
                            st.write(f"The displayed means differ by {delta:.2f} years. Check the full distribution before considering an age-gap rule.")
                        else:
                            st.warning("Only one outcome is present. Set the sidebar filter to All.")
                        continue_render=False
                    else:
                        continue_render=True
                    if continue_render:
                        with st.expander("Calculation settings"): st.text(str(p))
                        rose_table(result)
                        st.caption("All listed filters apply together. Rate = 100 × successful / pairs within each group. Means use all filtered rows per group. Gaps are absolute. Income is annual KRW, height cm, age years, DateMth months.")
                        if p["group"]=="Success" or any(x[0]=="Success" for x in p["filters"]):
                            st.write("Outcome defines these samples. Compare their characteristics only. Remove outcome restrictions to assess success rates.")
                        elif p["metric"]!="Success":
                            st.write(f"Compare the mean {p['metric']} with the median before setting benchmarks. A few extremes can shift the average.")
                        elif len(result)>1:
                            spread=result["Rate %"].max()-result["Rate %"].min()
                            st.write(f"Observed range spans {spread:.2f} percentage points. "+("Pilot outreach across both cohorts and compare acquisition cost and retention before shifting budget." if p["group"]=="BothUnder35" else "Test voluntary timeline check-ins and track second dates. Dating duration cannot be known at introduction." if p["group"]=="DatingBand" else "Check whether differences persist within age bands before changing matching policy. Avoid excluding groups."))
                        else:
                            st.write(f"Use {result.iloc[0]['Rate %']:.2f}% as a historical benchmark for these {int(result.Pairs.sum())} pairs. Compare a new pilot using the same outcome definition.")
                        if result["Rate %"].isin([0,100]).any(): st.warning("Extreme rates may reflect how this teaching file was built. Validate on new records before acting.")
                        if result.Pairs.min()<30: st.warning("At least one group has fewer than 30 couples. Treat estimates as exploratory.")
            except (ValueError,TypeError,KeyError,IndexError):
                if isinstance(p,dict) and p.get("filters"):
                    st.warning("The proposed filters could not be applied or returned no rows. Check the filters below and try removing one.")
                    st.text(str(p))
                else:
                    st.warning("The analysis request could not be interpreted. Ask for one grouping and one measure, such as success rate by female occupation.")
            except Exception as exc:
                st.error({401:"OpenAI rejected the API key. Check the key in the sidebar.",403:"This project lacks access to the requested model.",404:"Model unavailable. Check access to gpt-4o-mini.",429:"OpenAI reports a usage or rate limit. Check remaining credits before retrying."}.get(getattr(exc,"status_code",0),f"Analysis failed ({type(exc).__name__}). Try a workbook button."))
    st.caption("Missing from history: intent, personality, rejection feedback, marketing spend, churn and the precise success criteria. These marriages cannot measure signup conversion.")
with lab:
    st.subheader("Two voices, one timeline")
    st.write("Hypothetical inputs only. No link to historical outcomes or API calls.")
    choices=[]
    for col,name in zip(st.columns(2),["Partner A","Partner B"]):
        col.write(name)
        choices.append([col.selectbox(label,options,key=name+label) for label,options in [("Marriage timeline",["Exploring","Within 6 months","6–24 months","Later"]),("Social style",["Quiet","Flexible","Outgoing"]),("Children",["Undecided","Yes","No"])]])
    for i,topic in enumerate(["timing","social energy","family plans"]):
        if choices[0][i]!=choices[1][i]: st.write(f"Discuss {topic} together. What feels flexible and what feels essential?")
    if choices[0]==choices[1]: st.write("Same selections. Ask each person what those answers mean before assuming alignment.")
