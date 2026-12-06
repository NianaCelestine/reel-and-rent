import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
st.set_page_config(page_title='Reel & Rent | Inventory Investment Analysis',page_icon='📀',layout='wide')
NAVY='#13243A'; GOLD='#B87920'; TEAL='#087F83'; INK='#182B40'; MUTED='#526579'; GRID='#E6EDF4'; PAPER='#FFFFFF'; CORAL='#B95C49'
colors={1:GOLD,2:TEAL}
st.markdown('''<style>
:root{--rr-ink:#172B46;--rr-muted:#52657A;--rr-border:#DFE7EF;--rr-gold:#A96B16;--rr-teal:#087F83}
.stApp{background:#F2F5F9;color:var(--rr-ink)}
.block-container{max-width:1440px;padding:1.4rem 2rem 2.5rem}
[data-testid="stHeader"]{background:transparent}
[data-testid="stVerticalBlock"]{gap:.8rem}
[data-testid="stHorizontalBlock"]{gap:1rem}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stVerticalBlock"][style*="border"]{border-radius:16px}
[data-testid="stVerticalBlockBorderWrapper"]{background:#FFFFFF;border-color:var(--rr-border)!important;box-shadow:0 3px 12px #172B4608}
[data-testid="stMetric"]{background:#FFFFFF;border:1px solid var(--rr-border);border-top:3px solid #087F83;border-radius:12px;padding:13px 17px;min-height:90px}
[data-testid="stMetricValue"]{color:var(--rr-ink);font-size:1.9rem;font-weight:650;letter-spacing:-.04em}
[data-testid="stMetricLabel"]{color:var(--rr-muted)}
.hero{background:linear-gradient(115deg,#14263F 0%,#203C58 72%,#17535C 100%);color:white;padding:25px 30px;border-radius:16px;display:flex;gap:20px;align-items:center}
.hero svg{flex-shrink:0;width:58px;height:58px}
.hero small{color:#F2C77D;letter-spacing:2.2px;font-weight:700;font-size:11px}
.hero h1{color:white;margin:3px 0;font-size:32px;letter-spacing:-.035em;line-height:1.15}
.hero p{color:#D6E3EF;margin:0;font-size:13px}
.decision{background:#E7F4F2;border:1px solid #BBDDD8;border-left:5px solid #087F83;border-radius:12px;padding:14px 20px;color:var(--rr-ink)}
.decision small{letter-spacing:1.4px;font-weight:750;font-size:10px;color:#086B70}
.decision h2{margin:3px 0;font-size:23px;color:var(--rr-ink);line-height:1.2}
.decision p{margin:0;color:#34576A;font-size:13px}
.eyebrow{color:#98621A;font-size:10px;font-weight:750;letter-spacing:1.7px;margin:0}
.panel-title{font-size:1.18rem!important;line-height:1.3;margin:0!important;color:var(--rr-ink);letter-spacing:-.018em}
.note{background:#F0F5FA;border-left:3px solid #527A9E;padding:11px 13px;border-radius:6px;color:#29435D;font-size:13px;line-height:1.5;margin:0}
.note b{font-size:10px;letter-spacing:1px;color:#426788}
.section-title{font-size:18px;font-weight:700;color:var(--rr-ink);margin:12px 0 0;letter-spacing:-.02em;display:flex;align-items:center;gap:12px}
.section-title:after{content:"";height:1px;background:var(--rr-border);flex:1}
[data-testid="stCaptionContainer"]{color:var(--rr-muted);font-size:12px}
[data-testid="stButtonGroup"] button,[data-testid="stSegmentedControl"] button{border-radius:8px!important;min-height:34px;font-size:12px}
[data-testid="stButtonGroup"] button[aria-pressed="true"],[data-testid="stSegmentedControl"] button[aria-pressed="true"],button[data-testid="stBaseButton-segmented_controlActive"]{background:#203C58!important;color:white!important;border-color:#203C58!important}
[data-testid="stPlotlyChart"]{border-radius:8px;overflow:hidden}
@media(max-width:700px){.block-container{padding:1rem .85rem}.hero{padding:18px;gap:12px}.hero h1{font-size:25px}.hero svg{width:44px;height:44px}.decision h2{font-size:20px}}

/* Responsive web layout */
html,body{max-width:100%;overflow-x:hidden}
.block-container{width:100%;max-width:1440px;box-sizing:border-box;padding:clamp(3.2rem,5vh,4rem) clamp(1rem,2.5vw,2.5rem) 2rem}
[data-testid="stHorizontalBlock"]{align-items:stretch;gap:clamp(.65rem,1.3vw,1.2rem)}
[data-testid="stColumn"]{min-width:0!important}
[data-testid="stColumn"] > div{min-width:0}
[data-testid="stPlotlyChart"],[data-testid="stDataFrame"]{width:100%;min-width:0;max-width:100%}
[data-testid="stPlotlyChart"]{overflow:visible}
[data-testid="stMetric"]{min-height:0;height:100%;box-sizing:border-box}
[data-testid="stMetricValue"]{font-size:clamp(1.35rem,2.1vw,1.9rem)}
[data-testid="stMetricLabel"] p{white-space:normal}
[data-testid="stVerticalBlockBorderWrapper"]{min-width:0}
.hero{padding:clamp(16px,2vw,28px);margin:0}
.hero h1{font-size:clamp(24px,2.6vw,36px)}
.hero p{line-height:1.5}
.panel-title{overflow-wrap:anywhere}
.note{overflow-wrap:anywhere}
[data-testid="stButtonGroup"]{max-width:100%}
[data-testid="stButtonGroup"] button{white-space:normal}
@media(min-width:1001px){
 [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] > [data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"]{height:100%}
}
@media(max-width:1000px){
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(:has(> [data-testid="stColumn"]:nth-child(3))){flex-wrap:wrap!important}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(:has(> [data-testid="stColumn"]:nth-child(3))) > [data-testid="stColumn"]{flex:1 1 100%!important;width:100%!important}
}
@media(max-width:700px){
 .block-container{padding:3.2rem .85rem 1.5rem}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(4)){flex-wrap:wrap!important}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(4)) > [data-testid="stColumn"]{flex:1 1 calc(50% - .6rem)!important;width:calc(50% - .6rem)!important;min-width:0!important}
 .hero{align-items:flex-start}.hero small{letter-spacing:1px}.hero p{font-size:12px}
 .decision{padding:12px 14px}.section-title{font-size:16px}
 [data-testid="stMetric"]{padding:10px 12px}
}
</style>''',unsafe_allow_html=True)
st.markdown('''<div class="hero"><svg width="76" height="76" viewBox="0 0 76 76"><rect width="76" height="76" rx="16" fill="#E9BB69"/><circle cx="38" cy="38" r="27" fill="none" stroke="#13243A" stroke-width="3"/><circle cx="38" cy="38" r="8" fill="#13243A"/><path d="M38 15 A23 23 0 0 1 61 38 M38 61 A23 23 0 0 1 15 38" fill="none" stroke="#13243A" stroke-width="6"/></svg><div><small>REEL &amp; RENT / RETAIL INTELLIGENCE</small><h1>Where to Invest in Inventory</h1><p>July 2005 rental performance · Store and category analysis · 10-copy allocation decision</p></div></div>''',unsafe_allow_html=True)
@st.cache_data
def load():
 d=pd.read_csv(Path(__file__).with_name('dvd_july_2005.csv')); d['rental_date']=pd.to_datetime(d.rental_date,errors='coerce'); return d
d=load(); r=d[d.rental_id.notna()]; expected={(s,c) for s in [1,2] for c in ['Action','Comedy','Family']}; assert set(d[['store_id','category_name']].itertuples(index=False,name=None))==expected; assert r.rental_date.between('2005-07-01','2005-08-01',inclusive='left').all(); assert d.inventory_id.notna().all()
s=d.groupby(['store_id','category_name']).agg(copies=('inventory_id','nunique'),rentals=('rental_id','nunique')).reset_index(); s=s.merge(r.groupby(['store_id','category_name']).customer_id.nunique().rename('customers').reset_index(),how='left').fillna({'customers':0}); s['rate']=s.rentals/s.copies; s['label']='Store '+s.store_id.astype(str)+' · '+s.category_name; s['color']=s.store_id.map(colors); ranked=s.sort_values(['rate','rentals','label'],ascending=[False,False,True]); w,a=ranked.iloc[0],ranked.iloc[1]; o=s.sort_values('rentals',ascending=False).copy(); o['display']=o.label.where(o.label!=w.label,o.label+' ★'); lead=o.iloc[0]; reach=s.loc[s.customers.idxmax()]; gap=(w.rate/a.rate-1)*100

def note(t):
 st.markdown(f'<div class="note"><b>MANAGEMENT TAKEAWAY</b><br>{t}</div>',unsafe_allow_html=True)
def heading(n,t,sub):
 st.markdown(f'<div class="eyebrow">{n} / {t}</div>',unsafe_allow_html=True)
 st.markdown(f'<h3 class="panel-title">{sub}</h3>',unsafe_allow_html=True)
def style(f,h=265):
 f.update_layout(template='plotly_white',height=h,paper_bgcolor=PAPER,plot_bgcolor=PAPER,font=dict(family='Inter, Arial, sans-serif',color=INK,size=12),margin=dict(l=12,r=36,t=22,b=42),hoverlabel=dict(bgcolor=NAVY,font_color='white'),showlegend=False)
 f.update_xaxes(gridcolor=GRID,automargin=True,zeroline=False)
 f.update_yaxes(gridcolor=GRID,automargin=True,showgrid=False,zeroline=False)
 return f
def show(f,key):
 st.plotly_chart(f,use_container_width=True,theme=None,key=key,config={'displayModeBar':'hover','displaylogo':False,'responsive':True})
def select_points(f,key):
 f.update_layout(clickmode='event+select',dragmode=False)
 f.update_traces(selected=dict(marker=dict(opacity=1)),unselected=dict(marker=dict(opacity=.65)),selector=dict(type='scatter'))
 return st.plotly_chart(f,use_container_width=True,theme=None,key=key,on_select='rerun',selection_mode='points',config={'displayModeBar':False,'displaylogo':False})
def bars(frame,metric,axis,fmt,chartkey,highlight='All groups',clickable=False):
 labels=frame.display.tolist()
 opacity=[1 if highlight=='All groups' or highlight==l else .28 for l in frame.label]
 f=go.Figure(go.Bar(y=labels,x=frame[metric],orientation='h',marker=dict(color=frame.color,opacity=opacity),width=.58,text=[format(v,fmt) for v in frame[metric]],textposition='outside',cliponaxis=False,customdata=frame[['rentals','copies','customers']],hovertemplate='%{y}<br>%{customdata[0]} rentals · %{customdata[1]} copies<br>%{customdata[2]} distinct customers<extra></extra>'))
 style(f)
 if clickable:
  f.update_layout(clickmode='event+select',dragmode=False)
  f.update_traces(selected=dict(marker=dict(opacity=1)),unselected=dict(marker=dict(opacity=.65)))
 f.update_yaxes(categoryorder='array',categoryarray=labels,autorange='reversed')
 f.update_xaxes(title=axis,range=[0,frame[metric].max()*1.25])
 if clickable:
  st.plotly_chart(f,use_container_width=True,theme=None,key=chartkey,on_select='rerun',selection_mode='points',config={'displayModeBar':False,'displaylogo':False})
 else:
  show(f,chartkey)
for col,(label,value) in zip(st.columns(4),[('July checkouts',f'{r.rental_id.nunique():,}'),('Stocked copies',f'{d.inventory_id.nunique():,}'),('Idle copies',f'{d.inventory_id.nunique()-r.inventory_id.nunique():,}'),('Approved purchase','10 DVDs')]):
 col.metric(label,value)
st.markdown(f'<div class="decision"><small>RECOMMENDED ALLOCATION</small><h2>{w.label} · 10 DVDs</h2><p>{w.rate:.3f} rentals per copy · {gap:.2f}% ahead of {a.label}</p></div>',unsafe_allow_html=True)
st.markdown('<div style="font-size:12px;color:#52657A;display:flex;gap:18px;flex-wrap:wrap"><span><b style="color:#B87920">●</b> Store 1</span><span><b style="color:#087F83">●</b> Store 2</span><span>★ Recommended allocation</span><span>Finalist comparisons: gold = Family, navy = Action</span></div>',unsafe_allow_html=True)
st.markdown('<div class="section-title">Market performance</div>',unsafe_allow_html=True)
left,right=st.columns([1,1],gap='medium')
with left:
 with st.container(border=True):
  heading('01','DEMAND','Store 1 Action leads rental demand')
  st.caption('Click a bar to highlight it. Double-click empty chart space to clear the selection.')
  bars(o,'rentals','July checkouts',',.0f','demand_click',clickable=True)
  note(f'{lead.label} leads with {lead.rentals} rentals, versus {w.rentals} for {w.label}. Volume alone does not account for inventory.')
with right:
 with st.container(border=True):
  heading('02','PRODUCTIVITY','Family leads on rentals per copy')
  order=st.segmented_control('Sort groups',['Highest utilization first','Match rental demand'],default='Highest utilization first',key='productivity_order',label_visibility='collapsed') or 'Highest utilization first'
  p=o.sort_values('rate',ascending=False) if order=='Highest utilization first' else o
  f=go.Figure(go.Scatter(x=p.rate,y=p.display,mode='markers+text',marker=dict(color=p.color,size=15),text=p.rate.map(lambda x:f'{x:.3f}'),textposition='middle right',customdata=p[['rentals','copies']],hovertemplate='%{y}<br>%{x:.4f} rentals per copy<br>%{customdata[0]} rentals / %{customdata[1]} copies<extra></extra>'))
  style(f)
  f.update_yaxes(categoryorder='array',categoryarray=p.display.tolist(),autorange='reversed')
  f.update_xaxes(title='Rentals per stocked copy (zoomed scale)',range=[p.rate.min()-.025,p.rate.max()+.045])
  f.add_vline(x=s.rentals.sum()/s.copies.sum(),line_dash='dot',line_color=MUTED)
  select_points(f,'productivity_'+str(order))
  st.caption('Click a dot to highlight · Dotted line: overall utilization.')
  note(f'{w.rentals} / {w.copies} = {w.rate:.3f}, versus {a.rentals} / {a.copies} = {a.rate:.3f} for {a.label}. Idle copies are included.')
results=[]
for v in [w,a]:
 g=d[(d.store_id==v.store_id)&(d.category_name==v.category_name)]
 films=g.groupby(['film_id','film_title']).agg(rentals=('rental_id','nunique'),copies=('inventory_id','nunique')).reset_index().sort_values(['rentals','film_title','film_id'],ascending=[False,True,True])
 top=films.head(3); hit=top.iloc[0]; rest=g[g.film_id!=hit.film_id]
 results.append(dict(label=v.label,top=top,share=100*top.rentals.sum()/v.rentals,total=v.rentals,baseline=v.rate,adjusted=rest.rental_id.nunique()/rest.inventory_id.nunique(),hit=hit,remaining_r=rest.rental_id.nunique(),remaining_c=rest.inventory_id.nunique(),color=colors[v.store_id]))
st.markdown('<div class="section-title">Audience and catalog</div>',unsafe_allow_html=True)
left,right=st.columns([4,6],gap='medium')
with left:
 with st.container(border=True):
  heading('03','CUSTOMER REACH','Action reaches the most customers')
  st.caption('Distinct customers, not repeat visits.')
  v=s.pivot(index='store_id',columns='category_name',values='customers').reindex(index=[1,2],columns=['Action','Comedy','Family'])
  f=go.Figure(go.Heatmap(z=v.values,x=v.columns.tolist(),y=['Store 1','Store 2'],colorscale=[[0,'#F4E9D1'],[.5,'#D5B67A'],[1,'#946015']],zmin=0,zmax=float(v.values.max()),showscale=False,xgap=5,ygap=5,hovertemplate='%{y} · %{x}<br>%{z} distinct customers<extra></extra>'))
  style(f,270)
  f.update_xaxes(side='top',showgrid=False)
  f.update_yaxes(autorange='reversed')
  for i,store in enumerate([1,2]):
   for j,cat in enumerate(v.columns):
    n=int(v.iloc[i,j])
    f.add_annotation(x=cat,y=f'Store {store}',text=f'<b>{n}</b>',showarrow=False,font=dict(size=19,color='white' if n>v.values.max()*.72 else NAVY))
  show(f,'reach_heatmap')
  st.caption('Darker cells indicate more distinct customers; hover for exact counts.')
  note(f'{reach.label} has the broadest reach. {w.label} served {int(w.customers)} customers versus {int(a.customers)} for {a.label}.')
with right:
 with st.container(border=True):
  heading('04','CATALOG DEPTH','Neither finalist depends on a few hits')
  st.caption('Share of all rentals attributable to the three leading titles.')
  f=go.Figure()
  labels=[]; values=[]; shades=[]; details=[]
  for i,z in enumerate(results):
   for _,film in z['top'].iterrows():
    labels.append(('Family' if i==0 else 'Action')+' · '+film.film_title)
    values.append(100*film.rentals/z['total'])
    shades.append(GOLD if i==0 else NAVY)
    details.append(int(film.rentals))
  f.add_trace(go.Bar(y=labels,x=values,orientation='h',marker_color=shades,text=[f'{n} rentals · {v:.2f}%' for n,v in zip(details,values)],textposition='outside',cliponaxis=False,customdata=details,hovertemplate='%{y}<br>%{customdata} rentals · %{x:.2f}%<extra></extra>'))
  style(f,300)
  f.update_layout(margin=dict(l=8,r=18,t=8,b=40),clickmode='event+select',dragmode=False)
  f.update_traces(selected=dict(marker=dict(opacity=1)),unselected=dict(marker=dict(opacity=.65)))
  f.update_yaxes(categoryorder='array',categoryarray=labels,autorange='reversed',tickfont=dict(size=11))
  f.update_xaxes(title='Share of category rentals (%)',range=[0,max(values)*1.95],ticksuffix='%')
  st.plotly_chart(f,use_container_width=True,theme=None,key='named_titles',on_select='rerun',selection_mode='points',config={'displayModeBar':False})
  st.caption('Combined top-three share: '+ ' · '.join(f"{z['label']}: {z['share']:.2f}%" for z in results))
  note(f"Top three titles account for {results[0]['share']:.2f}% versus {results[1]['share']:.2f}% of rentals. Both catalogs have dispersed demand. Ties are ordered alphabetically.")
st.markdown('<div class="section-title">Investment resilience</div>',unsafe_allow_html=True)
with st.container(border=True):
 heading('05','STRESS TEST','Family retains its lead without the top film')
 exclude=st.segmented_control('Inventory scenario',['Include top films','Exclude top films'],default='Include top films',key='scenario_buttons',label_visibility='collapsed')=='Exclude top films'
 key='adjusted' if exclude else 'baseline'
 newgap=(results[0]['adjusted']/results[1]['adjusted']-1)*100
 currentgap=(results[0][key]/results[1][key]-1)*100
 chart,detail=st.columns([5,4],gap='medium')
 with chart:
  st.caption('Selected scenario · rentals per stocked copy')
  labels=[z['label'] for z in results]
  f=go.Figure(go.Bar(y=labels,x=[z[key] for z in results],orientation='h',marker_color=[GOLD,NAVY],width=.38,text=[f"{z[key]:.4f}" for z in results],textposition='outside',cliponaxis=False,hovertemplate='%{y}<br>%{x:.4f} rentals per copy<extra></extra>'))
  style(f,180)
  f.update_layout(clickmode='event+select',dragmode=False,margin=dict(l=8,r=25,t=5,b=40))
  f.update_traces(selected=dict(marker=dict(opacity=1)),unselected=dict(marker=dict(opacity=.65)))
  f.update_yaxes(categoryorder='array',categoryarray=labels,autorange='reversed')
  f.update_xaxes(range=[0,1.75],title='Rentals per stocked copy',dtick=.5)
  st.plotly_chart(f,use_container_width=True,theme=None,key='stress_'+key,on_select='rerun',selection_mode='points',config={'displayModeBar':False})
  st.caption('Zero-based scale preserves the true magnitude of the difference.')
 with detail:
  st.metric('Family advantage · selected scenario',f'{currentgap:.2f}%')
  st.markdown('**Recommendation unchanged: 10 DVDs to Family**')
  st.caption('The lead is narrow in both scenarios; this test is not a forecast of incremental demand.')
 rows=[]
 for z in results:
  rows.append({'Finalist':z['label'],'All titles':f"{z['baseline']:.4f}",'Top film removed':f"{z['adjusted']:.4f}",'Change':f"{100*(z['adjusted']/z['baseline']-1):+.2f}%",'Film removed':z['hit'].film_title,'Rentals / copies removed':f"{int(z['hit'].rentals)} / {int(z['hit'].copies)}",'Selected rentals / copies':f"{z['remaining_r'] if exclude else z['total']} / {z['remaining_c'] if exclude else z['remaining_c']+z['hit'].copies}"})
 st.dataframe(pd.DataFrame(rows),hide_index=True,use_container_width=True)
 note(f"The original advantage is {gap:.2f}%; after removing both top titles and their inventory, it is {newgap:.2f}%. The selected scenario leader is {max(results,key=lambda z:z[key])['label']}.")
st.divider(); st.subheader('Investment decision'); st.write(f'Allocate all 10 additional copies to **{w.label}**. Its inventory-adjusted demand leads the six options. The margin is small; distribute purchases across titles and monitor availability and subsequent rentals.'); st.caption('Limitations: one month of historical checkouts, no stockout or lost-demand observations, and no evidence of incremental profitability. The extract treats current inventory as July stock, as specified in the assignment.')
with st.expander('Data quality and methodology'):
 st.write(f'{len(d):,} extract rows · {d.duplicated().sum()} duplicate rows · six validated groups · {d.inventory_id.nunique()-r.inventory_id.nunique()} idle copies'); st.dataframe(ranked[['label','copies','rentals','customers','rate']].round(4),hide_index=True); st.write('Distinct inventory IDs include idle copies; distinct nonblank rental IDs count checkouts; customer IDs are counted only on rental rows. Finalists are the two highest baseline utilization groups. Ties in film rentals are resolved alphabetically, then by film ID.')
