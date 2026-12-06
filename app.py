import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
st.set_page_config(page_title='Reel & Rent | July 2005',page_icon='📀',layout='wide')
NAVY='#13243A'; GOLD='#B77918'; TEAL='#087F83'; INK='#182B40'; MUTED='#526579'; GRID='#E0E7EE'; PAPER='#FFFEFA'; CORAL='#B95C49'
colors={1:GOLD,2:TEAL}
st.markdown('''<style>.block-container{max-width:1380px;padding-top:1.5rem;padding-bottom:2rem} .stApp{background:#F5F2EB} [data-testid="stMetric"]{background:white;border:1px solid #DCE4EC;border-radius:12px;padding:18px} [data-testid="stMetricValue"]{color:#13243A} .hero{background:#13243A;color:white;padding:28px 32px;border-radius:14px;margin-bottom:24px;display:flex;gap:22px;align-items:center}.hero small{color:#E9BB69;letter-spacing:3px}.hero h1{color:white;margin:5px 0;font-size:34px}.hero p{color:#C9D6E4;margin:0}.note{background:white;border-left:4px solid #B77918;padding:16px 20px;border-radius:5px;margin:0 0 4px;color:#182B40;line-height:1.55}.eyebrow{color:#526579;font-size:12px;font-weight:700;letter-spacing:2px;margin-top:20px} .decision{background:#EDE4D1;border:1px solid #DCC9A4;border-radius:12px;padding:18px 24px;color:#13243A}.decision small{letter-spacing:2px;font-weight:700;font-size:11px}.decision h2{margin:4px 0;color:#13243A}.decision p{margin:0;color:#526579} [data-testid='stVerticalBlockBorderWrapper']{background:#FFFEFA;border-radius:14px} .note b{font-size:10px;letter-spacing:1px;color:#8A641F} .note{background:#F5F0E5;font-size:13px;padding:12px 14px} .eyebrow{margin-top:0;color:#8A641F}  .panel-title{font-size:1.22rem!important;line-height:1.25;margin:0 0 .35rem!important;color:#13243A} [data-testid="stVerticalBlock"]{gap:.65rem} [data-testid="stMetric"]{padding:12px 16px} .hero{margin-bottom:8px;padding:22px 28px} .decision{padding:14px 20px} [data-testid="stHeading"] h3{font-size:1.05rem;color:#526579;letter-spacing:.02em} [data-testid="stButtonGroup"] button{border-radius:7px!important;min-height:34px} [data-testid="stButtonGroup"] button[aria-pressed="true"]{background:#13243A!important;color:white!important;border-color:#13243A!important} </style>''',unsafe_allow_html=True)
st.markdown('''<div class="hero"><svg width="76" height="76" viewBox="0 0 76 76"><rect width="76" height="76" rx="16" fill="#E9BB69"/><circle cx="38" cy="38" r="27" fill="none" stroke="#13243A" stroke-width="3"/><circle cx="38" cy="38" r="8" fill="#13243A"/><path d="M38 15 A23 23 0 0 1 61 38 M38 61 A23 23 0 0 1 15 38" fill="none" stroke="#13243A" stroke-width="6"/></svg><div><small>REEL &amp; RENT / RETAIL INTELLIGENCE</small><h1>The next 10 DVDs</h1><p>Inventory allocation briefing · July 2005 · Management decision</p></div></div>''',unsafe_allow_html=True)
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
def style(f,h=290):
 f.update_layout(template='plotly_white',height=h,paper_bgcolor=PAPER,plot_bgcolor=PAPER,font=dict(family='Arial',color=INK,size=12),margin=dict(l=12,r=36,t=22,b=42),hoverlabel=dict(bgcolor=NAVY,font_color='white'),showlegend=False)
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
st.caption('Gold = Store 1 · Teal = Store 2 · ★ = recommended allocation. July 2005.')
st.markdown('### Market performance')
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
  st.caption('Click a dot to highlight it. Dotted line = overall utilization.')
  note(f'{w.rentals} / {w.copies} = {w.rate:.3f}, versus {a.rentals} / {a.copies} = {a.rate:.3f} for {a.label}. Idle copies are included.')
results=[]
for v in [w,a]:
 g=d[(d.store_id==v.store_id)&(d.category_name==v.category_name)]
 films=g.groupby(['film_id','film_title']).agg(rentals=('rental_id','nunique'),copies=('inventory_id','nunique')).reset_index().sort_values(['rentals','film_title','film_id'],ascending=[False,True,True])
 top=films.head(3); hit=top.iloc[0]; rest=g[g.film_id!=hit.film_id]
 results.append(dict(label=v.label,top=top,share=100*top.rentals.sum()/v.rentals,total=v.rentals,baseline=v.rate,adjusted=rest.rental_id.nunique()/rest.inventory_id.nunique(),hit=hit,remaining_r=rest.rental_id.nunique(),remaining_c=rest.inventory_id.nunique(),color=colors[v.store_id]))
st.markdown('### Audience and catalog')
left,right=st.columns([5,6],gap='medium')
with left:
 with st.container(border=True):
  heading('03','CUSTOMER REACH','Action reaches the most customers')
  st.caption('Distinct customers, not repeat visits.')
  v=s.pivot(index='store_id',columns='category_name',values='customers').reindex(index=[1,2],columns=['Action','Comedy','Family'])
  f=go.Figure(go.Heatmap(z=v.values,x=v.columns.tolist(),y=['Store 1','Store 2'],colorscale=[[0,'#F4E9D1'],[.5,'#D5B67A'],[1,'#946015']],zmin=0,zmax=float(v.values.max()),showscale=False,xgap=5,ygap=5,hovertemplate='%{y} · %{x}<br>%{z} distinct customers<extra></extra>'))
  style(f,230)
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
  labels=[z['label']+(' ★' if i==0 else '') for i,z in enumerate(results)]
  for j,shade in enumerate([GOLD,'#D5A653','#E8C991']):
   shares=[100*z['top'].iloc[j].rentals/z['total'] for z in results]
   names=[z['top'].iloc[j].film_title for z in results]
   f.add_trace(go.Bar(y=labels,x=shares,orientation='h',name=f'Title {j+1}',marker_color=shade,customdata=names,text=[f'{v:.1f}%' for v in shares],textposition='inside',insidetextanchor='middle',hovertemplate='%{customdata}<br>%{x:.2f}% of all rentals<extra></extra>'))
  style(f,230)
  f.update_layout(barmode='stack',bargap=.55,showlegend=True,legend=dict(orientation='h',y=1.17,x=0))
  f.update_yaxes(autorange='reversed')
  f.update_xaxes(title='Share of all rentals (%)',range=[0,12],ticksuffix='%')
  for i,z in enumerate(results):
   f.add_annotation(x=z['share'],y=labels[i],text=f"<b>{z['share']:.2f}%</b>",showarrow=False,xanchor='left',xshift=5)
  show(f,'concentration_contributions')
  st.caption('Only the top three films are plotted; the remaining titles account for over 90% of rentals.')
  with st.expander('Inspect the six leading titles'):
   for z in results:
    st.markdown('**'+z['label']+'**')
    t=z['top']
    st.dataframe(pd.DataFrame({'Film':t.film_title,'Rentals':t.rentals,'Share':(100*t.rentals/z['total']).map(lambda x:f'{x:.2f}%')}),hide_index=True,use_container_width=True)
  note(f"Top three titles account for {results[0]['share']:.2f}% versus {results[1]['share']:.2f}% of rentals. Both catalogs have dispersed demand. Ties are ordered alphabetically.")
st.markdown('### Investment resilience')
with st.container(border=True):
 heading('05','STRESS TEST','Family retains its lead without the top film')
 exclude=st.segmented_control('Inventory scenario',['Include top films','Exclude top films'],default='Include top films',key='scenario_buttons',label_visibility='collapsed')=='Exclude top films'
 key='adjusted' if exclude else 'baseline'
 newgap=(results[0]['adjusted']/results[1]['adjusted']-1)*100
 currentgap=(results[0][key]/results[1][key]-1)*100
 chart,detail=st.columns([5,4],gap='medium')
 with chart:
  st.caption('Rentals per stocked copy · selected scenario')
  f=go.Figure()
  labels=[z['label']+(' ★' if i==0 else '') for i,z in enumerate(results)]
  vals=[z[k] for z in results for k in ['baseline','adjusted']]
  lo=min(vals)-.004; hi=max(vals)+.009
  for i,z in enumerate(results):
   shade=GOLD if i==0 else NAVY
   f.add_trace(go.Scatter(x=['All titles','Top film removed'],y=[z['baseline'],z['adjusted']],mode='lines+markers+text',name=z['label'],line=dict(color=shade,width=3),marker=dict(size=[13,7] if not exclude else [7,13],color=shade),text=[f"{z['baseline']:.4f}",f"{z['adjusted']:.4f}"],textposition='top center' if i==0 else 'bottom center',hovertemplate='%{x}<br>%{y:.4f} rentals per copy<extra></extra>'))
  style(f,280)
  f.update_layout(showlegend=True,legend=dict(orientation='h',y=1.15),margin=dict(l=35,r=35,t=35,b=35))
  f.update_yaxes(range=[lo,hi],tickformat='.3f',title='Rentals per copy',showgrid=True)
  f.update_xaxes(type='category',range=[-.3,1.3],showgrid=False)
  f.add_vrect(x0=.72 if exclude else -.28,x1=1.28 if exclude else .28,fillcolor=GOLD,opacity=.09,line_width=0,layer='below')
  show(f,'sensitivity_comparison')
  st.caption('Both scenarios shown on a fixed zoomed scale. The selected scenario is shaded; its metrics appear alongside.')
 with detail:
  st.metric('Family advantage over Action',f'{currentgap:.2f}%')
  st.caption('Selected scenario: '+('Top film removed' if exclude else 'All titles included'))
  for z in results:
   rentals=z['remaining_r'] if exclude else z['total']
   copies=z['remaining_c'] if exclude else z['remaining_c']+z['hit'].copies
   st.markdown(f"**{z['label']}** · {z[key]:.4f}")
   st.caption(f'{rentals} rentals / {copies} copies'+(f" · Excluded: {z['hit'].film_title}" if exclude else f" · Top film: {z['hit'].film_title}"))
 note(f"The original advantage is {gap:.2f}%; after removing both top titles and their inventory, it is {newgap:.2f}%. The selected scenario leader is {max(results,key=lambda z:z[key])['label']}.")
st.divider(); st.subheader('Investment decision'); st.write(f'Allocate all 10 additional copies to **{w.label}**. Its inventory-adjusted demand leads the six options. The margin is small; distribute purchases across titles and monitor availability and subsequent rentals.'); st.caption('Limitations: one month of historical checkouts, no stockout or lost-demand observations, and no evidence of incremental profitability. The extract treats current inventory as July stock, as specified in the assignment.')
with st.expander('Data quality and methodology'):
 st.write(f'{len(d):,} extract rows · {d.duplicated().sum()} duplicate rows · six validated groups · {d.inventory_id.nunique()-r.inventory_id.nunique()} idle copies'); st.dataframe(ranked[['label','copies','rentals','customers','rate']].round(4),hide_index=True); st.write('Distinct inventory IDs include idle copies; distinct nonblank rental IDs count checkouts; customer IDs are counted only on rental rows. Finalists are the two highest baseline utilization groups. Ties in film rentals are resolved alphabetically, then by film ID.')
