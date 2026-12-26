"""kitchen table over two weeks: plain glass, bare plate; roller clamp of the drip"""
from base import *
def lathe(pr,c=(0,0,0),n=60):return trimesh.Trimesh(np.asarray((m:=grid(lambda u,v:(np.interp(v*(len(pr)-1),range(len(pr)),[p[0] for p in pr])*np.cos(u*6.2832),np.interp(v*(len(pr)-1),range(len(pr)),[p[1] for p in pr]),np.interp(v*(len(pr)-1),range(len(pr)),[p[0] for p in pr])*np.sin(u*6.2832)),n,(len(pr)-1)*4+1)).vertices)+np.array(c),m.faces,process=False)
WD=hx('1a0c14 2e141c 482024 64302e 804438 9c5c48 b8785c d09878 e4ba9c f4dcc4 fff6ea');GL=hx('16283c 26405a 3a5c78 547a94 749aae 98b8c6 bcd4dc dceaee f2f8f8 ffffff ffffff');AM=hx('3a1c04 5e3004 8a4c08 b46c10 d88e1c f0ae38 fccc64 ffe49a fff4cc ffffff ffffff')
WL=hx('10142c 1a2040 262e56 34406e 465688 5c70a0 768cb6 94a8ca b4c4dc d4deec f2f6fa')
CAM=camera(-14,33,300,(-.02,.06,.02))
def table(fill,sun):
    P=[(BX(-1.4,1.4,-.06,0,-.75,1.6),None,WD,'wood3','tab'),(BX(-1.6,1.6,-1,3,-1.35,-1.30),None,WL,'wall','wall')]
    P.append((lathe([(.001,.012),(.15,.012),(.165,.018),(.235,.040),(.240,.046),(.230,.047),(.160,.026),(.145,.021),(.001,.020)],(-.14,0,.10)),None,K['linen'],'gloss','plate'));P.append((lathe([(.232,.0465),(.222,.0475),(.216,.045)],(-.14,.0008,.10)),None,WL,'x','rim'))
    f=[]
    for i,q in enumerate((-.024,-.008,.008,.024)):f.append(cyl((-.425+q,.012,.02),(-.425+q,.012,-.08),.0042,8))
    P.append((cat(*f,cyl((-.45,.012,.02),(-.40,.012,.02),.006,8),cyl((-.425,.012,.02),(-.425,.012,.30),.007,8)),None,K['steel'],'gloss','fork'))
    r=np.random.default_rng(2);P.append((cat(*[ball((-.14+r.normal(0,.06),.026,.10+r.normal(0,.05)),r.uniform(.004,.009)) for _ in range(9)]),None,AM,'x','crumb'))
    gx=(.27,0,.02);P.append((lathe([(.001,.0),(.062,.0),(.066,.012),(.080,.255),(.076,.255),(.0755,.25)] ,gx),None,GL,'gloss','glass'))
    P.append((lathe([(.0808,.247),(.0815,.256),(.076,.258),(.070,.20)],gx),None,K['linen'],'gloss','lip'))
    d=render(P,CAM,aon=14,aol=.25,edge=.012,shadow=sun,pls=[((.9,1.3,.3),1.2,.1)]);return d
def look(d,day,fill):
    a=lay(d,(.46,.44,.62) if not day else (.60,.56,.60),[(.70,.44,.20) if not day else (.18,.14,.10)],[1.8]).astype(float)
    X=d['X'];sh=d['sh'] if 'sh' in d else np.ones(d['m'].shape);k=(sh>.5)&d['m']&(X[...,1]<.5)
    if day:a[k]=np.clip(a[k]*np.array([1.35,1.22,1.0]),0,255);a[~k&d['m']]*=np.array([.62,.66,.86])
    y=X[...,1];h=lp(.03,.215,fill);G=pick(d,'glass');fr=G&(y<h)&(y>.016);v=np.clip(.40+.30*d['v']+.25*(y/h)-.18*np.abs((X[...,0]-.27)/.08+.1),0,.99);am=AM[(v*11).astype(int)];a[fr]=am[fr]*(1. if day else .72);a[G&(np.abs(y-h)<.004)&(y>.02)]=(255,226,150);f=pick(d,'glass','drink');u=(X[...,0]-.27)/.08;hl=f&(np.abs(u+.62)<.09)&(X[...,1]>.04)&(X[...,1]<.22);a[hl]=np.array([255,250,236]);return np.clip(a,0,255).astype(np.uint8)
def clamp(k):
    """k 0 open .. 1 shut: wheel runs down the ramp and pinches the tube"""
    y=lp(.42,-.36,k);L=[(cat(rbox(-.34,-.24,-.75,.75,-.20,.22,.03,2),rbox(.24,.34,-.75,.75,-.20,.22,.03,2),rbox(-.34,.34,-.75,.75,-.28,-.18,.03,2)),None,hx('0a2030 123248 1c4a66 286688 3a86aa 58a6c6 82c2d8 aedae6 d4eef2 f2fbfb ffffff'),'gloss','box')]
    w=grid(lambda u,v:((v-.5)*.40,.20*(1+.05*(int(u*47)%2))*np.cos(u*6.2832),.20*(1+.05*(int(u*47)%2))*np.sin(u*6.2832)),96,5);c=cat(*[grid(lambda u,v:(s*.20,.20*v*np.cos(u*6.2832),.20*v*np.sin(u*6.2832)),40,3) for s in(-1,1)]);R=rot(-300*k,0,0);m=cat(w,c);L.append((trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([0,y,.16]),m.faces,process=False),None,K['bottle'],'gloss','wheel'))
    def tb(u,v):yy=lp(1.9,-1.9,u);p=.6*k*np.exp(-((yy-y)/.13)**2);return np.array([.075*(1+.5*p)*np.cos(v*6.2832),yy,-.10+.075*(1-p)*np.sin(v*6.2832)])
    L.append((grid(tb,90,20),None,GL,'gloss','tube'));d=render(L,camera(-24,14,150,(0,0,0)),aon=12,aol=.3,edge=.03,pls=[((-1.4,1.6,2.0),2.4,.2)]);d['a']=lay(d,(.60,.56,.62),[(.56,.50,.42)]);return dict(im=d['a'],m=d['m'],tube=pick(d,'tube'))
if __name__=='__main__':
    T=[]
    for fill,sun,day in((1.,(.75,-.7,-.35),1),(.35,(.0,-.7,-.5),1),(.9,(-.75,-.6,-.4),1),(.12,None,0)):T.append(look(table(fill,sun),day,fill))
    o=dict(table=T,g=proj(CAM,(.27,.26,.02))[:2].tolist(),clamp=[clamp(k) for k in np.linspace(0,1,8)]);save('prop',o);shw('prop.png',*T,o['clamp'][0],o['clamp'][-1])
