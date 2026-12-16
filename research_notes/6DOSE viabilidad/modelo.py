import copy
IVA=1.10
def unit(p):
    s=p['sobre']
    pay=lambda g: g*0.015+0.25
    drop_net=p['p_drop']/IVA
    drop_cogs=7*s+p['caja7']+0.15
    drop_var=p['envio']+0.4+pay(p['p_drop'])+p['afil_drop']*p['pct_afil']
    club_net=p['p_club']/IVA
    club_cogs=30*s+1.0
    club_var=p['envio']+0.4+pay(p['p_club'])+0.3
    m1_net=p['p_m1']/IVA
    m1=m1_net-club_cogs-p['dispensador']-club_var+ (pay(p['p_club'])-pay(p['p_m1']))
    rec=club_net-club_cogs-club_var
    return dict(drop_net=drop_net,drop_cogs=drop_cogs,drop_var=drop_var,drop_cm=drop_net-drop_cogs-drop_var,
                club_net=club_net,club_cogs=club_cogs,club_var=club_var,rec=rec,m1=m1)

def ltv(p,f1,ch,H=24):
    u=unit(p); v=u['m1']; s=1-f1
    for m in range(2,H+1):
        v+=s*u['rec']; s*=(1-ch)
    return v

BASE=dict(sobre=0.50,caja7=1.0,envio=4.5,p_drop=19.90,p_club=39,p_m1=29,dispensador=4.0,afil_drop=3,pct_afil=0.3)

def sim(sc,p=BASE,verbose=False):
    u=unit(p)
    cash=-sc['inv_drop']   # inversion inicial Drop (ya incluye produccion 500 cajas)
    subs=0.0; rows=[]; mincash=cash; be=None; cum_prev=None
    inv_sobres=0  # stock de sobres para club (fuera del drop)
    for m in range(1,25):
        drop_sold=sc['drop_curve'][m-1] if m<=len(sc['drop_curve']) else 0
        new_from_drop=drop_sold*sc['conv']
        new_paid=sc['new'](m)
        new=new_from_drop+new_paid
        # cohort: first-month subs pay m1; churn f1 at first renewal, then ch
        # track simple: subs_old (>=2nd month) and subs_new
        if m==1: old=0.0; prevnew=0.0
        old=old*(1-sc['ch'])+prevnew*(1-sc['f1'])
        rev=drop_sold*u['drop_net']+new*(p['p_m1']/IVA)+old*u['club_net']
        cm=drop_sold*(u['drop_net']-u['drop_var'])  # cogs drop ya pagado en inversion
        cm+=new*u['m1']+old*u['rec']
        orders=new+old
        if orders>sc['fulfil_from']: cm-=orders*2.0  # 3PL pick&pack
        # afiliado club 9 EUR tras 2a caja sobre % afiliado
        cm-=prevnew*(1-sc['f1'])*9*sc['pct_afil_club']
        # retail expositor
        ret=sc['retail'](m); rev+=ret*1.50; cm+=ret*(1.50-p['sobre']-0.15)
        mkt=new_paid*sc['cac']
        fixed=sc['fixed'](m)
        # inventario: compra lotes cuando stock < 1 mes demanda
        need=(new+old)*30+ret
        target=max(sc['moq'],need)
        buy=max(0,target-(inv_sobres-need))
        lot_cost=buy*p['sobre']; inv_sobres+=buy-need
        cogs_month=need*p['sobre']
        cashflow=cm-mkt-fixed - lot_cost + cogs_month
        profit=cm-mkt-fixed
        cash+=cashflow
        mincash=min(mincash,cash)
        rows.append(dict(m=m,subs=old+new,rev=rev,cm=cm,mkt=mkt,fixed=fixed,profit=profit,cash=cash))
        prevnew=new
    be=None
    for i in range(len(rows)):
        if all(r['profit']>0 for r in rows[i:]): be=rows[i]['m']; break
    return rows,mincash,be

def fixed_b(m): return 350 if m<=12 else 700
def fixed_o(m): return 400 if m<=9 else (900 if m<=18 else 1800)
SC={
 'pesimista':dict(inv_drop=12500,drop_curve=[50,30,20,0,0,0],conv=0.10,new=lambda m:10+2*m,ch=0.15,f1=0.40,cac=45,fixed=lambda m:350,moq=5000,fulfil_from=400,pct_afil_club=0.3,retail=lambda m:0),
 'base':dict(inv_drop=11000,drop_curve=[200,150,100,50],conv=0.20,new=lambda m:min(25+8*m,220),ch=0.10,f1=0.30,cac=32,fixed=fixed_b,moq=10000,fulfil_from=300,pct_afil_club=0.4,retail=lambda m:0 if m<10 else 600),
 'optimista':dict(inv_drop=10000,drop_curve=[400,100],conv=0.30,new=lambda m:min(40+20*m,550),ch=0.07,f1=0.22,cac=24,fixed=fixed_o,moq=20000,fulfil_from=300,pct_afil_club=0.5,retail=lambda m:0 if m<7 else min(300*(m-6),6000)),
}
if __name__=='__main__':
    for k in ['low','base','high']:
        p=dict(BASE); p['sobre']={'low':0.35,'base':0.50,'high':0.75}[k]; p['caja7']={'low':0.7,'base':1.0,'high':1.5}[k]
        print(k,{a:round(b,2) for a,b in unit(p).items()})
    for f1,ch in [(0.22,0.07),(0.30,0.10),(0.40,0.15)]:
        print('LTV',f1,ch,round(ltv(BASE,f1,ch),1),'inf',round(ltv(BASE,f1,ch,200),1))
    for n,sc in SC.items():
        rows,mc,be=sim(sc)
        print('\n',n,'mincash',round(mc),'be',be)
        for q in range(8):
            r=rows[q*3:(q+1)*3]
            print(f"T{q+1} subs_fin {r[-1]['subs']:.0f} fact/mes {sum(x['rev'] for x in r)/3:.0f} cm/mes {sum(x['cm'] for x in r)/3:.0f} mkt {sum(x['mkt'] for x in r)/3:.0f} res/mes {sum(x['profit'] for x in r)/3:.0f} caja {r[-1]['cash']:.0f}")
        print('total rev',round(sum(x['rev'] for x in rows)),'total profit',round(sum(x['profit'] for x in rows)))
    # sensibilidad base: caja final m24
    def final(p=BASE,**kw):
        sc=copy.copy(SC['base']); sc.update(kw); rows,mc,be=sim(sc,p); return round(rows[-1]['cash']),round(mc),be
    print('\nSENS base',final())
    for name,kw in [('churn 7%',dict(ch=0.07,f1=0.22)),('churn 15%',dict(ch=0.15,f1=0.40)),('CAC 22',dict(cac=22)),('CAC 45',dict(cac=45)),('conv 10%',dict(conv=0.10)),('conv 30%',dict(conv=0.30))]:
        print(name,final(**kw))
    for name,mod in [('sobre 0.35',dict(sobre=0.35)),('sobre 0.75',dict(sobre=0.75)),('precio 35',dict(p_club=35)),('precio 45',dict(p_club=45)),('envio 3.5',dict(envio=3.5)),('envio 6',dict(envio=6.0))]:
        p=dict(BASE); p.update(mod); print(name,final(p))
