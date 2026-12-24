"""the night ward: him on the bed (one trouser leg rolled), the doctor with one fingertip on his calf. rendered from one side, then mirrored so the head is on the right like in the close-up"""
from ward import *
import ward as WM
from rr import C_
import rr
import leg0 as LG
import time;t0=time.time()
AA='/home/claude/px/vid/carpetfire/a/';TT='/home/claude/px/vid/carpetfire/t/'
XQ=1.18;WZ0,WZ1,WY0_,WY1_=.10,1.10,.50,1.62
G_=dict(cur=hx('2a1204 4a2206 743a0a a05a12 c67c1e e09e36 f2bc58 fad486 fde8b4 fff6dc ffffff'),gown=hx('04141c 08262e 0e3c42 165658 227270 328e88 4aa8a0 70c0b6 9cd6cc c8eae2 f0faf6'),hij=hx('1c0a1e 341238 501e54 6e2e72 8c4490 a862aa c084c0 d6a8d4 e8cae6 f5e6f4 ffffff'),
 shA=hx('16082e 28124c 3e1f70 563092 7048b0 8a64c8 a484da bea6e8 d8c8f2 ece4fa ffffff'),shB=hx('10202c 1c3444 2c4c60 40667e 58829c 749eb6 92b8cc b0cede cce0ea e6f0f6 ffffff'),grey=hx('26262c 3c3c44 56565e 70707a 8c8c96 a6a6b0 bebec6 d2d2d8 e4e4e8 f2f2f4 ffffff'))
def room_():
    X=XQ;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1);P=[(BX(-6,X,FL_-.05,FL_,-3.,3.),None,C_['floor'],'floor','floor')]
    P.append((cat(wx(0,.08,.28,3.,-3.,WZ0),wx(0,.08,.28,3.,WZ1,3.),wx(0,.08,WY1_,3.,WZ0,WZ1),wx(0,.08,.28,WY0_,WZ0,WZ1)),None,C_['wall'],'wall','wall'));P.append((wx(0,.08,FL_,.28,-3.,3.),None,C_['trou'],'wall','dado'));P.append((cat(wx(-.03,.0,.25,.31,-3.,3.),wx(-.02,0,FL_,FL_+.10,-3.,3.)),None,C_['rail'],'x','trim'))
    f=.05;P.append((cat(wx(-.03,.08,WY0_-f,WY1_+f,WZ0-f,WZ0),wx(-.03,.08,WY0_-f,WY1_+f,WZ1,WZ1+f),wx(-.03,.08,WY1_,WY1_+f,WZ0,WZ1),wx(-.10,.08,WY0_-f,WY0_,WZ0-.08,WZ1+.08),wx(.03,.05,WY0_,WY1_,(WZ0+WZ1)/2-.015,(WZ0+WZ1)/2+.015)),None,C_['rail'],'x','wf'));P.append((wx(.07,.075,WY0_-.02,WY1_+.02,WZ0-.02,WZ1+.02),None,C_['rail'],'x','tsky'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.15+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.60,1.80,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),150,20)
    P.append((cat(cur(1.28,2.6,58),cur(-2.6,-1.30,58)),None,G_['cur'],'cloth','cur'));P.append((cyl((X-.15,1.84,-2.9),(X-.15,1.84,2.9),.018),None,C_['rail'],'gloss','rail'))
    # wall lamp on an arm over the head, gas outlets
    P.append((cat(cyl((X,1.30,-.86),(X-.34,1.42,-.80),.014),cyl((X-.02,1.24,-.86),(X-.02,1.36,-.86),.03)),None,C_['rail'],'gloss','arm'));P.append((loft([np.stack([X-.36+r*np.cos(q),np.full(30,y),-.79+r*np.sin(q)],1) for r,y in((.012,1.50),(.05,1.49),(.10,1.38),(.105,1.36),(.095,1.36)) for q in [np.linspace(0,2*np.pi,30,endpoint=False)]]),None,G_['cur'],'gloss','shade'));P.append((ball((X-.36,1.375,-.79),.055),None,P2['white'],'flatc','bulb'))
    P.append((cat(rbox(X-.05,X,.44,.58,-.62,-.22,.012,2)),None,C_['rail'],'x','gas'));P.append((cat(*[cyl((X-.085,.51,z),(X-.04,.51,z),.028,18) for z in(-.54,-.42,-.30)]),None,G_['hij'],'gloss','outl'));return P
def bed_():
    W=W_-.05;m=rbox(-W,W,MT-.13,MT,-1.02,1.04,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);v=np.asarray(m.vertices);P=[(m,None,C_['sheet'],'sheet','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.21,MT-.15,-.98,1.06,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.22,1.07,1.12,.03,3),rbox(-W-.03,W+.03,MT-.24,MT+.66,-1.08,-1.03,.03,3)),None,C_['wall'],'gloss','frame'))
    P.append((cat(*[cyl((sx*.32,MT-.2,sz*.86),(sx*.32,FL_+.09,sz*.86),.022) for sx in(-1,1) for sz in(-1,1)],cyl((-.32,FL_+.2,-.86),(-.32,FL_+.2,.86),.014),cyl((.32,FL_+.2,-.86),(.32,FL_+.2,.86),.014)),None,C_['rail'],'gloss','leg'));P.append((cat(*[ball((sx*.32,FL_+.055,sz*.86),(.026,.055,.055)) for sx in(-1,1) for sz in(-1,1)]),None,P2['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.33,.33,u);z=lp(-1.0,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.085*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,C_['wall'],'cloth','pill'))
    P.append((rails(W+.05),None,C_['rail'],'gloss','rails'));return P
def rails(x,dy=0.):
    z0,z1=-.62,.62;return cat(cyl((x,MT+.34+dy,z0),(x,MT+.34+dy,z1),.018,18),cyl((x,MT+.02,z0),(x,MT+.02,z1),.014,14),*[cyl((x,MT+.34,z),(x,MT+.02,z),.010,12) for z in np.linspace(z0,z1,9)])
# ---- him
mirX=lambda v:np.asarray(v)*np.array([-1.,1,1])
LEG=trimesh.Trimesh(mirX(LG.SK0.vertices),LG.SK0.faces[:,::-1],process=False)
import bk_leg as BL
CUF=trimesh.Trimesh(mirX(BL.TR.vertices),BL.TR.faces[:,::-1],process=False)
def him_(P,who):
    sk,sh,tr=(C_['skA'],G_['shA'],C_['trou']) if who=='A' else (C_['skB'],G_['shB'],C_['trou2']);R=[pose('h_skinc',P,sk,'skin','skin'),pose('h_hair',P,P2['hair'] if who=='A' else G_['grey'],'hair','hair'),pose('h_shirt',P,sh,'cloth','shirt')]
    m=RAW['h_trou'];c=m.triangles_center;k=(c[:,0]>-.012)|(c[:,1]>-.16);q=trimesh.Trimesh(m.vertices,m.faces[k],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'h_trou'),q.faces,process=False),v,tr,'cloth','trou'))
    v=np.asarray(CUF.vertices);R.append((trimesh.Trimesh(poser(P)(v,'h_trou'),CUF.faces,process=False),v,tr,'cloth','trou'));v=np.asarray(LEG.vertices);R.append((trimesh.Trimesh(poser(P)(v,'h_boot'),LEG.faces,process=False),v,sk,'leg' if 0 else 'skin','leg'))
    m=RAW['h_boot'];k=m.triangles_center[:,0]>0;q=trimesh.Trimesh(m.vertices,m.faces[k],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'h_boot'),q.faces,process=False),v,C_['rail'],'cloth','sock'));return R
PR=dict(root=(0,.035,-.10),rroot=(-82,0,0),hipL=(-8,0,-3),hipR=(-6,0,4),knL=(6,0,0),knR=(4,0,0),waist=(42,0,0),neck=(10,-20,0),shL=(-4,0,-15),shR=(-4,0,15),elL=(-26,0,0),elR=(-26,0,0),sc=1.,sx=1.)
HUG=dict(shL=(-20,0,-6),shR=(-20,0,6),elL=(-80,24,0),elR=(-80,-24,0),twL=-90.,twR=90.)
def calf(P):return poser(P)(np.array([[-.219,-.567,-.036]]),'h_boot')[0]
COAT=hx('28304a 3c4666 566284 7280a0 8f9cb8 aab6cc c4cedd dbe2ec ecf0f6 f8fafc ffffff')
def dr(P,press=0.):
    """she stands on the far side of the bed, leans over, one finger out"""
    t=calf(P)+np.array([.03,.055-.03*press,.0]);D=dict(root=(.62,FL_+.90,.40),rroot=(0,-90,0),waist=(40,0,0),neck=(4,16,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88)
    H_=np.array(D['root']);D=hold1(D,t,'R',(-.85,-.5,.0),(0,-1,0));return dict(D,shL=(2,0,-10),elL=(-16,0,0),twL=0.)
def hold1(P,pt,side,down,palm,k_=0.):
    from bedr import _c
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);A=np.stack([wr,lp(wr,tip,.5),tip]);u=lambda q:np.array(q,float)/np.linalg.norm(q);d0=u(down);x0=np.array([-60,0,0,-40,0],float)
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:(x[3],x[4],0)}))(A,'h_skinc');return 900*((q[2]-pt)**2).sum()+.25*(1-u(q[2]-q[0])@d0)+.00004*((x-x0)**2).sum()+k_*(np.clip(np.abs(x[1:3])-22,0,None)**2).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=700,maxfev=700,adaptive=True));x=r.x;print('hold1',round(r.fun,4),x.round(0).tolist(),round(time.time()-t0,1),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:(x[3],x[4],0)})
def doc_(D):
    r=robe(dict());v=r[1];o=[pose('f_skin',D,C_['skA'],'skin','dskin'),pose('f_hijab',D,G_['hij'],'cloth','dhij'),armcut('h_skinc',D,C_['skA'],'skin',lambda c:isarm(c)&(c[:,1]<.13))[:4]+('dhand',),armcut('m_slv',D,COAT,'cloth',lambda c:c[:,1]>-9)[:4]+('dslv',),(trimesh.Trimesh(poser(D)(v,'b_tee'),r[0].faces,process=False),v,COAT,'cloth','coat'),bibm(D,G_['hij'],'dhij')];return o
PLN=[((XQ-.36,1.33,-.72),1.15,.12),((XQ-.2,1.5,.9),2.2,.25),((-2.2,2.2,.6),2.6,.35)]
CW=camera(56,17,168,(.05,.36,.10));CM=camera(36,10,360,(.0,.50,-.22))
import inspect
_ps=inspect.getsource(RM_paint) if 0 else None
import room as RM
_ps=inspect.getsource(RM.paint).replace("q=y-my+.001;","q=y-my+.001+(.0075*np.clip(x/w_,-1.2,1.2)**2-.004)*min(1,max(0,mouth-1));").replace("k=(q<-.0002)","k=(q<-.0002)").replace("(q>-.0050)&(np.abs(x)<w_*.8)","(q>-.0030)&(np.abs(x)<w_*.62)").replace("    if big:\n        put_(fr&(q<up)","    if big and mouth>1:\n        for y0 in(.845,.853):put_(fr&(np.abs(y-y0-.003*np.cos(x*120))<.0009)&(np.abs(x)<.028),(92,42,32))\n        put_(fr&(np.abs(np.abs(x)-.005)<.0011)&(np.abs(y-.826)<.007),(60,24,20))\n    if big:\n        put_(fr&(q<up)")
_g=dict(RM.__dict__);exec(_ps,_g);paint=_g['paint']
def go(P,cam,face,D=None,ao=11,who='A'):
    ps=room_()+bed_()+[(rails(-W_),None,C_['rail'],'gloss','rails')]+him_(P,who)+(doc_(D) if D else []);d=render(ps,cam,aon=ao,aol=.3,edge=.02,pls=PLN)
    paint(d,**dict(dict(bd=who=='A'),**face),who='skin');m,c=d['ovm'].copy(),d['ovc'].copy()
    if D:paint(d,o=1.,mouth=0.,brow=.2,who='dskin',bd=False);k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    d['ovm'],d['ovc']=m,c;e=d['e'];o={};b=pal_(d,.10+.62*d['v'])
    for n,i,am,col,g in(('n',0,(.42,.49,.76),(1.12,.82,.48),1.9),('d',1,(.52,.48,.60),(1.0,.70,.44),1.6)):
        L=np.minimum(d['PL'][i]*g,1.3)+.20*np.minimum(d['PL'][2],1);a=pal_(d,.10+.62*d['v']+.20*np.minimum(L,1))*(np.array(am)+q8(L)*np.array(col));a[e]=a[e]*.1+np.array([6,5,16]);o[n]=np.clip(a,0,255).astype(np.uint8)[:,::-1].copy()
    p=np.array(d['names']+[''])[d['pid']];o['n'][(p=='bulb')[:,::-1]]=(255,244,204);o['sky']=((p=='tsky')|~d['m'])[:,::-1].copy();fx=lambda q:(299-float(q[0]),float(q[1]));o['calf']=fx(proj(cam,calf(P)[None])[0]);o['mouth']=fx(proj(cam,poser(P)(np.array([[0,.735,.09]]),'h_hair'))[0]);o['leg']=(p=='leg')[:,::-1].copy();print(round(time.time()-t0,1),flush=True);return o
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 11
    J1=dict(PR,**HUG,root=(0,.045,-.10),waist=(66,0,0),neck=(-14,-26,6),hipR=(-58,0,5),knR=(74,0,0),anR=(8,0,0),hipL=(-14,0,-3),knL=(16,0,0));J2=dict(J1,waist=(70,0,-3),neck=(-24,-14,-8));J3=dict(J1,waist=(62,0,3),neck=(-6,-34,10))
    out={}
    if q:
        D0=dr(PR);out['w']=[go(PR,CW,dict(o=1.,brow=-.3),D0,ao),go(J1,CW,dict(o=.1,mouth=1.9,brow=-1.),D0,ao)];out['m']=[go(J1,CM,dict(o=.12,mouth=1.9,brow=-1.),None,ao)]
    else:
        D0=dr(PR);H=mix(dict(PR,twL=0.,twR=0.),J1,.5)
        out['w']=[go(PR,CW,dict(o=1.,brow=-.3),D0,ao),go(H,CW,dict(o=.5,mouth=.6,brow=-1.),D0,ao),go(J1,CW,dict(o=.1,mouth=1.9,brow=-1.),D0,ao),go(J2,CW,dict(o=.1,mouth=1.9,brow=-1.),D0,ao)]
        out['m']=[go(J3,CM,dict(o=.9,mouth=.5,brow=-1.),None,ao),go(J1,CM,dict(o=.35,mouth=1.9,brow=-1.),None,ao),go(J2,CM,dict(o=.10,mouth=1.9,brow=-1.),None,ao),go(J3,CM,dict(o=.10,mouth=1.8,brow=-1.),None,ao)]
        out['b']=[go(PR,CW,dict(o=1.,brow=.4),D0,ao,'B')];PB=dict(PR,neck=(6,-34,2));CB=camera(38,12,360,(-.02,.42,-.52));out['bm']=[go(PB,CB,dict(o=e,brow=.4),None,ao,'B') for e in(1.,.1)]
    pickle.dump(out,open(AA+('ward_q' if q else 'ward')+'.pkl','wb'));show([(o['n'],None) for k in out for o in out[k]],TT+'ward.png',1.5 if q else .8)
