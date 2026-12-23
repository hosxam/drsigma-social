"""a small side room in hospital: her propped up in bed facing us, grandson on a chair, a doctor"""
from b_tab import *
Z=-1.45;MTT=-.20
CV=camera(-7,14,305,(-.03,.265,0));LW=(.60,.36,-.98)
PLV=[((-1.5,2.0,1.9),3.0,.35),((LW[0]-.02,LW[1]+.02,LW[2]+.10),1.05,.10)]
WV=(-.86,-.20,.46,1.15)
def vroom():
    a,b,c,d=WV;P=[(BX(-4,4,F-.05,F,Z,6),None,PK['ink'][2:],'floor','floor')]
    P.append((cat(BX(-4,a,.02,2.6,Z-.06,Z),BX(b,4,.02,2.6,Z-.06,Z),BX(a,b,.02,c,Z-.06,Z),BX(a,b,d,2.6,Z-.06,Z)),None,PK['green'][2:],'wall','wall'));P.append((BX(-4,4,F,.02,Z-.05,Z),None,PK['teal'],'wall','dado'));P.append((rbox(-3,3,.0,.05,Z,Z+.03,.008,2),None,PK['cream'],'x','rail'))
    P.append((cat(BX(a-.04,a,c-.04,d+.04,Z-.05,Z+.03),BX(b,b+.04,c-.04,d+.04,Z-.05,Z+.03),BX(a-.04,b+.04,d,d+.04,Z-.05,Z+.03),BX(a-.07,b+.07,c-.05,c,Z-.05,Z+.10),BX((a+b)/2-.013,(a+b)/2+.013,c,d,Z-.05,Z-.01)),None,PK['cream'],'x','win'))
    # locker with the lamp
    x,y,z=LW;P.append((cat(rbox(x-.20,x+.20,F,-.02,z-.18,z+.18,.012,2),rbox(x-.22,x+.22,-.02,.005,z-.20,z+.20,.008,2)),None,PK['cream'],'gloss','lock'));P.append((cat(lathe([(.001,0),(.055,0),(.058,.015),(.022,.03),(.016,.16),(.001,.16)],36,None,(x,.005,z))),None,PK['blue'],'gloss','lbase'));P.append((lathe([(.125,0),(.075,.17),(.071,.17),(.121,0)],44,None,(x,.20,z)),None,hx('6a3a1c 90582c b47c40 d4a05c e8be7c f4d69e fce8c0 fff4dc ffffff ffffff'),'x','lshade'))
    # bed
    m=rbox(-.40,.40,MTT-.15,MTT,-1.05,.95,.05,5);P.append((m,None,PK['white'],'cloth','matt'))
    def pl(u,v):x=lp(-.36,.36,u);y=lp(MTT,.36,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**5);return (x,y,-.98+.30*(.36-y)*.6+.10*max(0,e)**.6+.004*math.sin(x*40+y*30))
    P.append((grid(pl,60,50),None,PK['white'],'cloth','pill'));P.append((cat(rbox(-.44,.44,MTT-.3,.42,-1.13,-1.08,.03,3)),None,PK['oak'],'wood3','head'))
    P.append((cat(*[cyl((s*.45,.02,-.55),(s*.45,.02,.25),.013) for s in(-1,1)],*[cyl((s*.45,-.3,q),(s*.45,.02,q),.011) for s in(-1,1) for q in(-.55,-.15,.25)]),None,PK['steel'],'gloss','rails'))
    return P
def blanket():
    def f(u,v):
        x=lp(-.47,.47,u);z=lp(-.46,.93,v);leg=.085*max(0,1-abs(abs(x)-.09)/.17)**.6*(1-.25*v)+.05*math.exp(-((z-.05)/.12)**2)*(abs(x)<.3);y=MTT+.02+leg if abs(x)<.41 else MTT+.02-(abs(x)-.41)*5.5
        if v<.06:y+=.012
        return (x if abs(x)<.41 else math.copysign(.41+.03*math.sin(z*30)**2+.02,x),y+.004*math.sin(x*24+z*12)+.002*math.sin(z*26-x*14),z)
    b=grid(f,90,80);h=grid(lambda u,v:tuple(np.array(f(u,lp(0,.10,v)))+np.array([0,.010,-.004])),90,8);return [(b,None,PK['teal'][1:],'cloth','blank'),(h,None,PK['cream'],'cloth','hem')]
SB=dict(hipL=(-88,0,-4),hipR=(-88,0,4),knL=(4,0,0),knR=(4,0,0))
def herb_(L,R,**kw):
    b=base('G',root=(0,MTT+.05,-.62),rroot=(0,0,0),waist=(-10,0,0),neck=(8,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**SB);b.update(kw);return hands_(b,L=L,R=R)
BL=((.15,.105,.33),(-.75,-.05,.65),(0,-1,.0));BR=((-.17,.115,.36),(.35,-.10,.9),(0,-1,.0))
def gman(P,sh='blue'):
    P=dict(dict(sc=.98,sx=.92),**P);m=RAW['b_tee'];return [armcut('h_skinc',P,SKB,'skin',lambda c:(isarm(c)&(c[:,1]<.13))|((c[:,1]>.585)&(np.abs(c[:,0])<.16)))[:4]+('skin',),pose('h_hair',P,Q['hairp'],'hair','hair'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,PK['ink'],'cloth','gtr')]+soft([armcut('m_slv',P,PK[sh],'cloth',lambda c:c[:,1]>-9)[:4]+('gslv',),pose('b_tee',P,PK[sh],'cloth','top')])
GP=dict(root=(-.56,-.40,-.22),rroot=(0,58,0),hipL=(-86,0,-8),hipR=(-86,0,8),knL=(84,0,0),knR=(84,0,0),waist=(14,0,0),neck=(2,10,0),shL=(-30,0,-6),shR=(-30,0,6),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.92)
def grands():
    k='gs';f=A_+'gs.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    P=hold2(GP,np.array([-.235,MTT+.24,-.24]),'L',(.85,-.12,-.35),(0,-1,0));P=hold2(P,np.array([-.40,-.10,.02]),'R',(.6,-.2,-.5),(0,-1,0));pickle.dump(P,open(f,'wb'));return P
DP=lambda:hands_(base('D',root=(.44,F+.915*.97,-.62),rroot=(0,-38,0),waist=(12,0,0),neck=(8,10,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0)),L=((.10,.33,.36),(-.5,.3,.7)),R=((-.09,.30,.40),(.5,.3,.7)))
def docw():
    P=DP();L,P=woman('D',P,extra=False);c=(hpt(P,'L')+hpt(P,'R'))/2+np.array([0,.05,0]);R0=rot(0,-38,0)@rot(-50,0,0);cb=rbox(-.10,.10,-.135,.135,-.008,.008,.006,3);pp=rbox(-.088,.088,-.12,.115,.009,.011,.001,2);T_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+c,m.faces,process=False)
    L=[(q[0],q[1],PK['white'] if q[4] in('m_slv','top','robe') else PK['ink'] if q[4] in('hijab','bib') else q[2],q[3],'d'+q[4]) for q in soft(L)];return L+[(T_(cb),None,PK['oak'],'wood3','clip'),(T_(pp),None,PK['cream'],'x','clipp')]
WHO['D']=dict(sk=SKB,hj=PK['ink'],dr=PK['white'],sc=.95,sx=.78)
LV=dict(n=(0,.5,(.22,.28,.46),(.17,.21,.38)),d=(0,1.35,(.58,.56,.50),(.36,.36,.40)),l=(1,1.9,(1.15,.82,.46),(.03,.02,.015)))
def shotw(k,aon=11):
    L=[];P=None
    if k!='bg':
        P=herb_(BL,BR,**dict(A=dict(neck=(14,14,5),waist=(-14,0,0)),B=dict(neck=(6,-26,0)),C=dict(neck=(4,0,0)))[k]);H_,P=woman('G',P,sit=False,extra=False);H_=[q for q in H_ if q[4] not in('robe','shoe')];sw=shawl(P,PK['wine']);r=np.asarray(sw[1]);cc=r[sw[0].faces].mean(1);kf=~(((np.abs(cc[:,0])>.150)&(cc[:,1]<.50))|(cc[:,1]<.30));sw=(trimesh.Trimesh(sw[0].vertices,sw[0].faces[kf],process=False),)+tuple(sw[1:]);L=soft(H_+[sw])
        if k in('B','C'):L+=gman(grands())
        if k=='A':L+=docw()
    d=render(vroom()+blanket()+L,CV,w=WP,h=HP,aon=aon,aol=.3,edge=.016,pls=PLV);fc=fmap(d) if P is not None else None
    m=c=None
    for who,kw in dict(A=[('dfskin',dict(brow=.2))],B=[('skin',dict(brow=.4,mouth=.0))],C=[('skin',dict(brow=.4))]).get(k,[]):
        if who=='dfskin':nm0=list(d['names']);d['names']=['fskin' if n==who else('_' if n=='fskin' else n) for n in nm0];paint(d,**dict(dict(o=1.,mouth=0.,bd=False),**kw),who='fskin');d['names']=nm0
        else:paint(d,**dict(dict(o=1.,mouth=0.,bd=False),**kw),who=who)
    o=lay(d,LV);nm=np.array(d['names']+['']);p=nm[d['pid']];o.update(z=d['z'].astype(np.float32),sky=~d['m'],lsh=p=='lshade',f=fc,pt=pts(CV,cal=(.12,.92,Z+.01),lamp=LW,hand=(-.2,-.0,-.24)));return o
if __name__=='__main__':
    q=sys.argv[1]=='q';I=[]
    for k in sys.argv[2:] or ['A','B','C']:
        o=shotw(k,4 if q else 11);I+=[np.clip(o['n']*.6+o['d']*.6+o['l']*.4,0,255).astype(np.uint8),np.clip(o['n']*.8+o['l']*.9,0,255).astype(np.uint8)];print(k,round(time.time()-t0,1),flush=True)
        if not q:dump('ward_'+k,o)
    saveim(I,'ward.png',1.2)
