import sys;sys.path.insert(0,'/home/claude/px/vid/borrowedache')

from ward import *
import ride as R
IVO,TEA,SKA=R.IVO,R.TEA,R.SKA
A=sys.argv[1:];t0=time.time()
PL_['linen0']=PL_['linen'];V_['wine']=TEA
def her2(P):
    o=[]
    for q in her(P)+low(P)+[bibm(dict(dict(sc=.97,sx=.88),**P),IVO,'bib')]:
        n=q[4];o.append(q[:2]+((IVO if n=='hijab' else SKA if n in('fskin','h_skinc') else q[2]),)+q[3:])
    return o
def low(P):
    R_=[];q=dict(dict(sc=.97,sx=.88),**P);f=poser(q);m=RAW['h_trou'];v=np.asarray(m.vertices,float).copy();n=np.asarray(m.vertex_normals);v2=v+n*(.010+.006*np.sin(v[:,1:2]*40+v[:,0:1]*30));R_.append((trimesh.Trimesh(f(v2,'h_trou'),m.faces,process=False),v,TEA,'cloth','robe'));return R_
def blanket(P):
    """light blanket up to the waist"""
    g=grid(lambda u,v:(lp(-.50,.50,u),MT+.02+.20*max(0,1-abs(2*u-1)**2.6)**.7*(1-.35*v)+.010*math.sin(u*34+v*9)+.008*math.sin(v*40+u*7),lp(-.10,1.02,v)),70,90);v=np.asarray(g.vertices).copy();e=np.abs(v[:,0])>.40;v[e,1]-=(np.abs(v[e,0])-.40)*2.2;return [(trimesh.Trimesh(v,g.faces,process=False),None,V_['mari'],'cloth','blk')]
SCR=R.hx('04161c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2 f2fbf6');CAP=R.hx('101c3c 182a56 223a74 2e4e92 4066ae 5a82c4 7a9ed6 9ebae4 c2d4ee e2ecf8 ffffff')
CW=camera(76,10,196,(.4,.50,-.20))
def wshot(ps,faces,aon=11):
    o=shot(ps,CW,aon=aon,faces=faces);return {k:o[k] for k in('f','s','r','lcd','win','cal','mlcd','pt')}
if __name__=='__main__':
    base=ward()+hbed()
    if 'ward' in A:
        PR=dict(PRP,neck=(10,-34,4),shR=(6,0,12),elR=(-14,0,0),shL=(6,0,-16),elL=(-10,0,0));o={}
        wr=poser(dict(dict(sc=.97,sx=.88),**PR))(np.array([[.335,.13,.0]]),'h_skinc')[0];print('wrist',wr)
        DP=dict(root=(.50,FL_+.90,.02),rroot=(0,-100,0),waist=(34,0,0),neck=(4,14,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);DP=hold(DP,wr+np.array([0.02,.045,.02]),'R',down=(-.7,-.6,-.2),dn=.12);DP=hold(DP,wr+np.array([.06,.06,.22]),'L',down=(-.8,-.6,.1),dn=.12)
        dd=lambda P:[q[:2]+((SCR if q[4] in('dslv','dtop','h_trou') else CAP if q[4]=='dhij' else q[2]),)+q[3:] for q in doc(P)]
        o['pulse']=[wshot(base+her2(PR)+blanket(PR)+dd(DP),(('fskin',dict(brow=.6,gaze=.002,mouth=.1)),('dskin',dict(brow=.4))))];print('p',time.time()-t0,flush=True)
        SD=dict(root=(.60,FL_+.92,.34),rroot=(0,-116,0),waist=(3,0,0),neck=(8,-14,0),shL=(4,0,-14),shR=(4,0,14),elL=(-16,0,0),elR=(-16,0,0),sc=.98,sx=.88)
        for n,(e,m) in dict(a=(1.,.05),b=(.15,.05)).items():o['watch_'+n]=wshot(base+her2(PR)+blanket(PR)+dd(SD),(('fskin',dict(brow=.3,o=e,mouth=m)),('dskin',dict(brow=.3,o=1. if n=='a' else 1.))));print(n,time.time()-t0,flush=True)
        pickle.dump(o,open(A_+'ward.pkl','wb'));showo([o['pulse'][0],o['watch_a'],o['watch_b']],'t/w.png')
    if 'ot' in A:
        X=[(BX(-3,3,FL_-.05,FL_,-2.5,2.5),None,SCR,'floor','floor'),(BX(-3,3,FL_,2.6,-1.75,-1.70),None,SCR,'wall','wall')]
        X.append((cat(*[BX(-3,3,y,y+.012,-1.70,-1.692) for y in np.arange(FL_+.3,2.5,.3)],*[BX(x,x+.012,FL_,2.6,-1.70,-1.692) for x in np.arange(-3,3,.3)]),None,V_['cur'],'x','tile'))
        def drp(u,v):x=lp(-1.02,1.02,u);a=lp(-1,1,v);w=.34;b=.16*math.exp(-((x)/.75)**4)+.10*math.exp(-((x-.72)/.12)**2);y=.10+b*max(0,1-(abs(a)*1.5)**2.4)**.6;z=a*.62;
        g=grid(lambda u,v:(lp(-1.05,1.05,u),(.06+(.19*math.exp(-((lp(-1.05,1.05,u)+.1)/.80)**6))*max(0,1-(abs(2*v-1)*1.75)**2.4)**.6) if abs(2*v-1)<.62 else .06-(abs(2*v-1)-.62)*1.9+.0, (2*v-1)*.62/1.*(1 if abs(2*v-1)<.62 else 1)*.75+.012*math.sin(u*70)*(abs(2*v-1)>.62)),130,80);X.append((g,None,CAP,'cloth','drape'));X.append((BX(-.28,.28,FL_,.0,-.18,.18),None,PL_['linen'],'x','tbl'))
        sg=lambda x,ry,k:dict(root=(x,FL_+.92,-.50),rroot=(0,ry,0),waist=(26+k,0,0),neck=(18,0,0),shL=(-44,0,-6),shR=(-44,0,6),elL=(-52,10,0),elR=(-52,-10,0),sc=.98,sx=.88)
        SG_=lambda P,x:hold(hold(P,np.array([x-.07,.33,-.10]),'R',down=(.35,-.5,.8),dn=.15),np.array([x+.07,.33,-.10]),'L',down=(-.35,-.5,.8),dn=.15)
        def surg(P,n):
            r=[]
            for q in doc(P):r.append(q[:2]+((SCR if q[4] in('dslv','dtop','h_trou') else CAP if q[4]=='dhij' else hx('0c2230 14384c 1e526c 2c6e8a 408aa4 5ca6ba 80c0ce a6d6de cae8ec e6f6f8 ffffff') if q[4]=='dhand' else q[2]),)+q[3:4]+(q[4]+n,))
            return r
        def lamp(x,y,z,s):
            c=[cyl((x,y,z),(x,y+.07,z),.34*s,40),cyl((x,y+.07,z),(x,y+.13,z),.12*s,20),cyl((x,y+.12,z),(x+.1,2.6,z),.022,8)];d=[ball((x+math.cos(a)*.20*s,y-.004,z+math.sin(a)*.20*s),(.075*s,.022,.075*s)) for a in np.arange(0,6.2,6.2832/6)]+[ball((x,y-.004,z),(.08*s,.022,.08*s))];return [(cat(*c),None,PL_['linen'],'gloss','lampb'),(cat(*d),None,hx('fff2c0 fff2c0 fff6d0 fff8da fffbe6 fffdf0 ffffff ffffff ffffff ffffff ffffff'),'flatc','lampl')]
        X+=surg(SG_(sg(-.42,8,0),-.30),'a')+surg(SG_(sg(.42,-8,2),.30),'b')+lamp(-.38,1.34,-.05,1.)+lamp(.46,1.50,-.15,.85);C=camera(0,-3,190,(0,.42,0));PLW[:]=[((0,1.25,.25),1.4,.2),((0,1.2,2.2),1.7,.25),((-1.6,1.,.4),1.2,.2)]
        o=shot(X,C,aon=11,faces=(('dskina',dict(brow=-.1,o=.7)),('dskinb',dict(brow=-.1,o=.7))));d=render(X,C,aon=1,aol=.3,edge=.02,pls=PLW);nm=np.array(d['names']+[''])[d['pid']];k=np.char.startswith(nm.astype(str),'dskin')&(d['A'][...,1]<.741+.10*(.03-np.abs(d['A'][...,0]+.006))*.3);e=k&~(np.roll(k,1,0)&np.roll(k,1,1)&np.roll(k,-1,1))
        for q,g in(('f',.8),('s',.9),('r',.4)):lu=(o[q]@np.array([.45,.35,.2]))[...,None]*np.array([.86,1.12,1.22])*1.15*g;o[q][k]=np.clip(lu,0,255).astype(np.uint8)[k];o[q][e]=(o[q][e]*.45).astype(np.uint8)
        o={k:o[k] for k in('f','s','r')};pickle.dump(o,open(A_+'ot.pkl','wb'));showo([o],'t/ot.png');print('ot',time.time()-t0)
