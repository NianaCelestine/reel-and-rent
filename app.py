import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
st.set_page_config(page_title='Reel & Rent | July 2005',page_icon='📀',layout='wide')
NAVY='#13243A'; GOLD='#B77918'; TEAL='#087F83'; INK='#182B40'; MUTED='#526579'; GRID='#E0E7EE'; PAPER='#FFFFFF'; CORAL='#B95C49'
colors={1:GOLD,2:TEAL}
st.markdown('''<style>.block-container{max-width:1450px;padding-top:2rem} .stApp{background:#F4F7FA} [data-testid="stMetric"]{background:white;border:1px solid #DCE4EC;border-radius:12px;padding:18px} [data-testid="stMetricValue"]{color:#13243A} .hero{background:#13243A;color:white;padding:28px 32px;border-radius:14px;margin-bottom:24px;display:flex;gap:22px;align-items:center}.hero small{color:#E9BB69;letter-spacing:3px}.hero h1{color:white;margin:5px 0;font-size:34px}.hero p{color:#C9D6E4;margin:0}.note{background:white;border-left:4px solid #B77918;padding:16px 20px;border-radius:5px;margin:0 0 24px;color:#182B40;line-height:1.55}.eyebrow{color:#526579;font-size:12px;font-weight:700;letter-spacing:2px;margin-top:20px}</style>''',unsafe_allow_html=True)
st.markdown('''<div class="hero"><svg width="76" height="76" viewBox="0 0 76 76"><rect width="76" height="76" rx="16" fill="#E9BB69"/><circle cx="38" cy="38" r="27" fill="none" stroke="#13243A" stroke-width="3"/><circle cx="38" cy="38" r="8" fill="#13243A"/><path d="M38 15 A23 23 0 0 1 61 38 M38 61 A23 23 0 0 1 15 38" fill="none" stroke="#13243A" stroke-width="6"/></svg><div><small>REEL &amp; RENT / RETAIL INTELLIGENCE</small><h1>The next 10 DVDs</h1><p>Inventory allocation briefing · July 2005 · Management decision</p></div></div>''',unsafe_allow_html=True)
@st.cache_data
def load():
 d=pd.read_csv(Path(__file__).with_name('dvd_july_2005.csv')); d['rental_date']=pd.to_datetime(d.rental_date,errors='coerce'); return d
d=load(); r=d[d.rental_id.notna()]; expected={(s,c) for s in [1,2] for c in ['Action','Comedy','Family']}; assert set(d[['store_id','category_name']].itertuples(index=False,name=None))==expected; assert r.rental_date.between('2005-07-01','2005-08-01',inclusive='left').all(); assert d.inventory_id.notna().all()
s=d.groupby(['store_id','category_name']).agg(copies=('inventory_id','nunique'),rentals=('rental_id','nunique')).reset_index(); s=s.merge(r.groupby(['store_id','category_name']).customer_id.nunique().rename('customers').reset_index(),how='left').fillna({'customers':0}); s['rate']=s.rentals/s.copies; s['label']='Store '+s.store_id.astype(str)+' · '+s.category_name; s['color']=s.store_id.map(colors); ranked=s.sort_values(['rate','rentals','label'],ascending=[False,False,True]); w,a=ranked.iloc[0],ranked.iloc[1]; o=s.sort_values('rentals',ascending=False).copy(); o['display']=o.label.where(o.label!=w.label,o.label+' ★'); lead=o.iloc[0]; reach=s.loc[s.customers.idxmax()]; gap=(w.rate/a.rate-1)*100

def note(t): st.markdown(f'<div class="note"><b>Management takeaway</b><br>{t}</div>',unsafe_allow_html=True)
def heading(n,t,sub):
 st.markdown(f'<div class="eyebrow">{n} / {t}</div>',unsafe_allow_html=True); st.subheader(sub)
def style(f,h=410):
 f.update_layout(template='plotly_white',height=h,paper_bgcolor=PAPER,plot_bgcolor=PAPER,font=dict(family='Arial',color=INK,size=13),margin=dict(l=55,r=55,t=40,b=65),legend=dict(orientation='h',y=1.12),hoverlabel=dict(bgcolor=NAVY,font_color='white')); f.update_xaxes(gridcolor=GRID,automargin=True); f.update_yaxes(gridcolor=GRID,automargin=True); return f
def show(f): st.plotly_chart(f,use_container_width=True,theme=None,config={'displayModeBar':True,'displaylogo':False,'responsive':True})
for col,(label,value) in zip(st.columns(4),[('July checkouts',f'{r.rental_id.nunique():,}'),('Stocked copies',f'{d.inventory_id.nunique():,}'),('Idle copies',f'{d.inventory_id.nunique()-r.inventory_id.nunique():,}'),('Approved purchase','10 DVDs')]): col.metric(label,value)
st.subheader(f'Recommendation: {w.label}'); st.write(f'Highest utilization at **{w.rate:.3f} rentals per copy**; only {gap:.2f}% ahead of {a.label}.'); st.caption('Gold = Store 1 · Teal = Store 2 · ★ = recommended allocation. All figures cover July 2005.')
heading('01','DEMAND','Rental volume: '+lead.label+' leads the market')
f=go.Figure(go.Bar(x=o.display,y=o.rentals,marker_color=o.color,text=o.rentals,textposition='outside',customdata=o[['copies','customers']],hovertemplate='%{x}<br>%{y} rentals<br>%{customdata[0]} copies<br>%{customdata[1]} customers<extra></extra>')); style(f); f.update_yaxes(title='July checkouts (count)',range=[0,o.rentals.max()*1.22]); f.update_xaxes(title='Store and category',showgrid=False); f.add_hline(y=s.rentals.mean(),line_dash='dot',line_color=MUTED,annotation_text=f'Mean: {s.rentals.mean():.1f}',annotation_position='top right'); show(f); note(f'{lead.label} recorded {lead.rentals} rentals, {lead.rentals-w.rentals} more than {w.label}. It also stocked {lead.copies-w.copies} more copies. Volume alone is not sufficient to allocate inventory.')
heading('02','PRODUCTIVITY',w.label+' makes the most of existing stock')
sort_mode=st.radio('Shelf ordering',['Match rental demand','Highest utilization first'],horizontal=True)
p=o if sort_mode=='Match rental demand' else o.sort_values('rate',ascending=False)
f=go.Figure();
for _,v in p.iterrows(): f.add_trace(go.Scatter(x=[0,v.rate],y=[v.display]*2,mode='lines',line=dict(color=v.color,width=3),opacity=.45,showlegend=False,hoverinfo='skip'))
f.add_trace(go.Scatter(x=p.rate,y=p.display,mode='markers+text',marker=dict(color=p.color,size=15),text=p.rate.map(lambda x:f'{x:.3f}'),textposition='middle right',showlegend=False,customdata=p[['rentals','copies']],hovertemplate='%{y}<br>%{x:.4f} rentals/copy<br>%{customdata[0]} rentals / %{customdata[1]} copies<extra></extra>')); style(f); f.update_xaxes(title='July rentals per stocked copy',range=[0,p.rate.max()*1.2]); f.update_yaxes(title='Store and category',categoryorder='array',categoryarray=p.display.tolist(),autorange='reversed',showgrid=False); avg=s.rentals.sum()/s.copies.sum(); f.add_vline(x=avg,line_dash='dot',line_color=MUTED,annotation_text=f'Overall {avg:.3f}',annotation_position='top left'); show(f); note(f'{w.rentals} checkouts / {w.copies} copies = {w.rate:.3f}, versus {a.rentals} / {a.copies} = {a.rate:.3f} for {a.label}. The {gap:.2f}% lead is marginal; idle copies are included in both denominators.')
heading('03','CUSTOMER REACH',reach.label+' serves the broadest audience')
f=go.Figure();
for store in [1,2]:
 v=s[s.store_id==store]; f.add_trace(go.Scatter(x=v.category_name,y=[f'Store {store}']*len(v),mode='markers+text',marker=dict(size=v.customers,sizemode='area',sizeref=2*s.customers.max()/95**2,color=colors[store],line=dict(color=NAVY,width=[3 if x==w.label else 0 for x in v.label])),text=[f'{int(n)}'+(' ★' if l==w.label else '') for n,l in zip(v.customers,v.label)],textposition='middle center',textfont=dict(color='white',size=16),name=f'Store {store}',hovertemplate='%{y} · %{x}<br>%{text} distinct customers<extra></extra>'))
style(f,380); f.update_xaxes(title='Film category',categoryorder='array',categoryarray=['Action','Comedy','Family'],range=[-.55,2.55],showgrid=False); f.update_yaxes(title='Rental store',categoryorder='array',categoryarray=['Store 1','Store 2'],range=[1.6,-.6],showgrid=False); show(f); note(f'{w.label} reached {int(w.customers)} distinct customers versus {int(a.customers)} for {a.label}. Bubble area encodes distinct customers; repeat rentals do not inflate audience size.')
results=[]
for v in [w,a]:
 g=d[(d.store_id==v.store_id)&(d.category_name==v.category_name)]; films=g.groupby(['film_id','film_title']).agg(rentals=('rental_id','nunique'),copies=('inventory_id','nunique')).reset_index().sort_values(['rentals','film_title','film_id'],ascending=[False,True,True]); top=films.head(3); hit=top.iloc[0]; rest=g[g.film_id!=hit.film_id]; results.append(dict(label=v.label,top=top,share=100*top.rentals.sum()/v.rentals,total=v.rentals,baseline=v.rate,adjusted=rest.rental_id.nunique()/rest.inventory_id.nunique(),hit=hit,remaining_r=rest.rental_id.nunique(),remaining_c=rest.inventory_id.nunique(),color=colors[v.store_id]))
heading('04','CATALOG DEPTH',min(results,key=lambda z:z['share'])['label']+' has less concentrated demand')
f=make_subplots(rows=1,cols=2,specs=[[{'type':'domain'},{'type':'domain'}]],subplot_titles=[w.label+' ★',a.label]); palette=[GOLD,TEAL,CORAL,'#DCE4EC']
for i,z in enumerate(results):
 t=z['top']; f.add_trace(go.Pie(labels=t.film_title.tolist()+['All other titles'],values=t.rentals.tolist()+[z['total']-t.rentals.sum()],hole=.73,sort=False,marker=dict(colors=palette,line=dict(color='white',width=2)),textinfo='none',hovertemplate='%{label}<br>%{value} rentals · %{percent}<extra></extra>',showlegend=False),1,i+1); dom=f.data[-1].domain; f.add_annotation(x=sum(dom.x)/2,y=.5,xref='paper',yref='paper',text=f"<b>{z['share']:.2f}%</b><br>Top three",showarrow=False,font=dict(size=18))
style(f,350); f.update_layout(margin=dict(l=35,r=35,t=65,b=15)); show(f)
for col,z in zip(st.columns(2),results):
 with col:
  st.markdown('**'+z['label']+' — rental share by title**'); t=z['top']; table=pd.DataFrame({'Film':t.film_title,'Rentals':t.rentals,'Share':(100*t.rentals/z['total']).map(lambda x:f'{x:.2f}%')}); table.loc[len(table)+100]=['All other titles',z['total']-t.rentals.sum(),f"{100-z['share']:.2f}%"]; st.dataframe(table,hide_index=True,use_container_width=True)
note(f"Top three titles account for {results[0]['share']:.2f}% of {w.label} rentals and {results[1]['share']:.2f}% of {a.label} rentals. Both catalogs exhibit dispersed demand. Tied titles are ordered alphabetically.")
heading('05','STRESS TEST','Does the investment case survive removing the biggest hit?')
exclude=st.radio('Scenario',['Include top films','Exclude top films'],horizontal=True)=='Exclude top films'
key='adjusted' if exclude else 'baseline'
scenario='Top title excluded' if exclude else 'All titles included'
f=go.Figure()
for i,z in enumerate(results):
 rate=z[key]
 rentals=z['remaining_r'] if exclude else z['total']
 copies=z['remaining_c'] if exclude else z['remaining_c']+z['hit'].copies
 f.add_trace(go.Scatter(x=[z['label']+(' ★' if i==0 else '')],y=[rate],mode='markers+text',name=z['label'],marker=dict(color=z['color'],size=22,symbol='circle' if i==0 else 'diamond',line=dict(color=NAVY,width=2)),text=[f'{rate:.4f}'],textposition='top center',customdata=[[rentals,copies]],hovertemplate='%{x}<br>%{y:.4f} rentals per copy<br>%{customdata[0]} rentals / %{customdata[1]} copies<extra></extra>'))
style(f,410)
vals=[z[k] for z in results for k in ['baseline','adjusted']]
pad=max(.005,(max(vals)-min(vals))*.45)
f.update_layout(title=dict(text=scenario+' · '+max(results,key=lambda z:z[key])['label']+' leads',x=.03),showlegend=False,margin=dict(l=65,r=55,t=75,b=65))
f.update_yaxes(title='Rentals per stocked copy (zoomed axis)',range=[min(vals)-pad,max(vals)+pad],tickformat='.3f')
f.update_xaxes(title='Finalist store and category',showgrid=False,type='category')
show(f)
st.caption('Fixed zoomed axis across scenarios for a fair comparison. Change the scenario to recalculate the displayed comparison.')
for col,z in zip(st.columns(2),results):
 col.metric(z['label'],f"{z[key]:.4f}")
 if exclude:
  col.caption(f"Excluded: {z['hit'].film_title} · {z['hit'].rentals} rentals / {z['hit'].copies} copies. Recalculated: {z['remaining_r']} rentals / {z['remaining_c']} copies.")
 else:
  col.caption(f"All titles included: {z['total']} rentals / {z['remaining_c']+z['hit'].copies} copies.")
newgap=(results[0]['adjusted']/results[1]['adjusted']-1)*100; note(f"The original advantage is {gap:.2f}%; after removing both top titles and their inventory, it is {newgap:.2f}%. {'The recommendation retains its lead.' if newgap>0 else 'The recommendation no longer leads; investigate title-specific demand.'} The selected scenario leader is {max(results,key=lambda z:z[key])['label']}.")
st.divider(); st.subheader('Investment decision'); st.write(f'Allocate all 10 additional copies to **{w.label}**. Its inventory-adjusted demand leads the six options. The margin is small; distribute purchases across titles and monitor availability and subsequent rentals.'); st.caption('Limitations: one month of historical checkouts, no stockout or lost-demand observations, and no evidence of incremental profitability. The extract treats current inventory as July stock, as specified in the assignment.')
with st.expander('Data quality and methodology'):
 st.write(f'{len(d):,} extract rows · {d.duplicated().sum()} duplicate rows · six validated groups · {d.inventory_id.nunique()-r.inventory_id.nunique()} idle copies'); st.dataframe(ranked[['label','copies','rentals','customers','rate']].round(4),hide_index=True); st.write('Distinct inventory IDs include idle copies; distinct nonblank rental IDs count checkouts; customer IDs are counted only on rental rows. Finalists are the two highest baseline utilization groups. Ties in film rentals are resolved alphabetically, then by film ID.')
