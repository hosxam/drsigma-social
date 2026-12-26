from oset import *
A=[a for a in sys.argv[1:] if a!='test'];AL=not A
ZD=.13;RY=-108;ROOT=(.57,0.,ZD)
C1=camera(74,12,218,(.40,.45,-.275));C2=camera(-100,9,236,(.40,.42,-.16))
def stand(**k):return base('D',**dict(dict(root=ROOT,rroot=(0,RY,0),neck=(8,4,0),waist=(2,0,0),shL=(2,0,-12),elL=(-20,0,0),shR=(2,0,12),elR=(-20,0,0)),**k))
Rr=rot(0,RY,0);loc=lambda p:np.array(ROOT)+Rr@np.array(p,float)
def lerpP(A,B,k):return {q:(tuple(np.array(A[q],float)*(1-k)+np.array(B[q],float)*k) if np.ndim(A[q]) else float(A[q])*(1-k)+float(B[q])*k) for q in A}
from scipy.spatial.transform import Rotation as Ro,Slerp
CS=1.12
def cR(tilt,yaw=0,roll=0):
    """chart axes in her frame: x right for the viewer, page normal to the viewer and up"""
    n=np.array([0,math.sin(math.radians(tilt)),math.cos(math.radians(tilt))]);x=np.array([1.,0,0]);z=np.cross(x,n);return rot(0,yaw,0)@np.stack([x,n,z],1)@rot(0,roll,0)
# her right hand carries it by the bottom of the spine
P0=stand();SP=np.array([.02,.33,.335])
HF=hands_(P0,R=((-.03,.150,.300),(.35,.85,.35),(.3,.2,.9)),L=((.255,.265,.295),(-.45,.70,.45),(-.2,.1,.95)))
HM=hands_(P0,R=((-.40,.12,.16),(-.2,-.3,.9)));HM=dict(HM,shL=(2,0,-12),elL=(-24,0,0),twL=0.)
HB=hands_(P0,R=((-.06,.06,-.235),(.95,-.12,.0),(0,.1,1.)),L=((.10,.03,-.25),(-.95,-.12,.0),(0,.1,1.)))
def quadp(cam,ang,R,t):
    a=rot(0,0,ang);g=lambda q:t+R@(np.array(q)*CS);G=lambda q:t+R@((a@np.array(q)+np.array([0,.018,0]))*CS);H2=.31/2
    r=[g((x,.016,z)) for x,z in((.014,-H2+.014),(.214,-H2+.014),(.214,H2-.016),(.014,H2-.016))];l=[G((x,-.004,z)) for x,z in((.214,-H2+.014),(.014,-H2+.014),(.014,H2-.016),(.214,H2-.016))];return proj(cam,np.array(r))[:,:2],proj(cam,np.array(l))[:,:2]
def pose_k(k):
    """0 open in front .. 1 shut in front .. 2 at her side .. 3 behind"""
    if k<=1:P,ang,R,t=HF,lp(158,0,k),cR(22,lp(11,0,k)),SP
    elif k<=2:
        q=k-1;P=lerpP(HF,HM,q);ang=0;s=Slerp([0,1],Ro.from_matrix(np.stack([cR(22),rot(0,70,0)@cR(10,0,20)])));R=s(q).as_matrix();t=lp(SP,np.array([-.40,.24,.24]),q)
    else:
        q=k-2;P=lerpP(HM,HB,q);ang=0;R0=rot(0,70,0)@cR(10,0,20);Rb=rot(0,180,0)@cR(-4,0,-28);s=Slerp([0,1],Ro.from_matrix(np.stack([R0,Rb])));R=s(q).as_matrix();t=lp(np.array([-.40,.24,.24]),np.array([.06,.17,-.285]),q)+np.array([-.10,0,-.02])*math.sin(math.pi*q)
    return P,ang,Rr@R,loc(t)
def W1(k,cam=C1,bg=None,fd={},fm={}):
    P,ang,R,t=pose_k(k);r,_=doctor(P);d=shoto(bg+r+chart(ang,R,t,CS),cam,(('fskinD',dict(dict(brow=.1),**fd)),('skin',dict(dict(smile=1,brow=.3),**fm))));o=slim(d);o['q']=quadp(cam,ang,R,t);print('W1',k,round(time.time()-t0,1),flush=True);return o
def tbx(w,h,d):
    import importlib;hx_=hx;PB=hx_('081c40 0c2a5c 10397a 164a98 1e5cb4 2a70cc 3c86de 569cea 78b4f2 a0ccf8 d0e8fe')
    return [(rbox(-w/2,w/2,-h/2,h/2,-d/2,d/2,.004,3),None,K_['white'],'x','bxw'),(rbox(-w/2-.002,w/2+.002,-h*.40,-h*.16,-d/2-.002,d/2+.002,.003,3),None,PB,'x','bxb')]
if __name__=='__main__':
    if 'hook' in A or AL:
        bg=wardset()+patient();o={};o['k']=[W1(k,bg=bg) for k in((0,1,2,3) if T else (0,.35,.7,1,1.35,1.7,2,2.35,2.7,3))]
        if not T:o['ko']=[W1(0,bg=bg,fd=dict(mouth=.35)),W1(0,bg=bg,fd=dict(o=.05)),W1(0,bg=bg,fm=dict(o=.05))]
        save('hook',o);pic('hook',[x['im'] for x in o['k'][::1 if T else 3]],1.2)
    if 'back' in A or AL:
        bg=wardset(False)+patient(dict(MANP,neck=(6,34,-4)));o=dict(k=[W1(3,C2,bg,fm=f) for f in((dict(),) if T else (dict(),dict(o=.05)))]);save('back',o);pic('back',[x['im'] for x in o['k']],1.6)

    GR=G_['grey']
    if 'ks' in A:
        o=pickle.load(open(A_+'hook.pkl','rb'));bg=wardset()+patient();o['ks']=[W1(0,bg=bg,fd=dict(smile=1,brow=.7)),W1(0,bg=bg,fd=dict(smile=1,brow=.7),fm=dict(o=.05))];save('hook',o)
    if 'exam' in A or AL:
        bg=wardset()+patient();pm=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**MANP);ch=poser(pm)(np.array([[-.02,.43,.125],[-.02,.43,.30]]),'b_tee');cp=ch[0];n=ch[1]-ch[0];n/=np.linalg.norm(n);RT=(.52,0,-.06);CE=camera(74,14,262,(.38,.42,-.42));o=dict(k=[])
        for q in((0.,) if T else (0.,1.)):
            B=base('D',root=RT,rroot=(0,-122,0),neck=(14,-10,4),waist=(20+q,0,0),shL=(4,0,-13),elL=(-26,0,0),shR=(-20,0,10),elR=(-40,0,0));tp=np.linalg.inv(rot(0,-122,0))@(cp+n*(.078-.006*q)+np.array([.035,.02,.075])-np.array(RT));P=hands_(B,R=(tuple(tp),tuple(np.linalg.inv(rot(0,-122,0))@np.array([-.55,.25,-.8])),tuple(np.linalg.inv(rot(0,-122,0))@(-n))))
            r,Pd=doctor(P);f=poser(Pd);nk=f(np.array([[-.075,.60,.10],[.075,.60,.10],[-.05,.46,.21],[.05,.46,.21],[0,.36,.25]],float),'b_tee');h=cp+n*.045;y=nk[4]+np.array([-.05,.02,-.02])
            st=[(cat(tube(bz([nk[0],nk[2],y],20),.0085,8),tube(bz([nk[1],nk[3],y],20),.0085,8),tube(bz([y,y+[-.02,-.14,-.02],(y+h)/2+[-.10,-.12,0],h+n*.05+[-.06,-.05,.03],h],40),.0085,8)),None,K_['red'],'gloss','stub'),(cyl(cp+n*.022,cp+n*.052,.034,24),None,GR,'gloss','sdisc')]
            d=shoto(bg+r+st,CE,(('fskinD',dict(brow=.1)),('skin',dict(smile=1,brow=.3))));x=slim(d);x['pt']=proj(CE,cp[None])[0,:2];o['k'].append(x);print('exam',time.time()-t0,flush=True)
        save('exam',o);pic('exam',[x['im'] for x in o['k']],1.6)
    if 'sit' in A or AL:
        SR=(.58,-.16,.05);RyS=-112;iv=np.linalg.inv(rot(0,RyS,0));CS_=camera(74,15,250,(.36,.40,-.315));o=dict(k=[])
        cc=np.array([.08,.205,-.075]);nn=np.array([-.62,.78,.0]);nn/=np.linalg.norm(nn);xx=np.array([0,0,1.]);Rc=np.stack([xx,nn,np.cross(xx,nn)],1)
        # stool and the woman on it, chart lying open on the blanket between the two
        B=base('D',root=SR,rroot=(0,RyS,0),neck=(16,-20,0),waist=(12,0,0),shL=(-16,0,-6),shR=(-20,0,6),elL=(-44,0,0),elR=(-46,0,0),hipL=(-84,0,-4),hipR=(-84,0,4),knL=(82,0,0),knR=(80,0,0))
        hp=lambda w,u,n:(tuple(iv@(np.array(w)-np.array(SR))),tuple(iv@np.array(u,float)),tuple(iv@np.array(n,float)))
        P1=hands_(B,R=hp((.16,.325,.03),(-.7,-.25,-.35),(0,-1,.1)),L=hp((.20,.25,.215),(-.8,-.2,-.2),(0,-1,0)))
        mP=dict(MANP,neck=(16,-26,2),waist=(46,0,0));bg=wardset()+patient(mP)
        for m,ey,mk in(((0,1.,{}),) if T else ((0,1.,{}),(.5,1.,{}),(1.,1.,{}),(0,.05,{}),(0,1.,dict(neck=(24,-26,2))),(0,1.,dict(neck=(20,-26,2))))):
            r,_=doctor(P1);b=bg if not mk else wardset()+patient(dict(mP,**mk));d=shoto(b+r+chart(172,Rc,cc,1.12,slip=False),CS_,(('fskinD',dict(brow=.6,mouth=m,o=ey)),('skin',dict(smile=.0 if not mk else 1,brow=.6))));x=slim(d)
            a_=rot(0,0,172);H2=.155;g=lambda q:cc+Rc@(np.array(q)*1.12);G=lambda q:cc+Rc@((a_@np.array(q)+np.array([0,.018,0]))*1.12);x['q']=(proj(CS_,np.array([g((x_,.016,z)) for x_,z in((.014,-H2+.014),(.214,-H2+.014),(.214,H2-.016),(.014,H2-.016))]))[:,:2],proj(CS_,np.array([G((x_,-.004,z)) for x_,z in((.214,-H2+.014),(.014,-H2+.014),(.014,H2-.016),(.214,H2-.016))]))[:,:2]);o['k'].append(x);print('sit',time.time()-t0,flush=True)
        save('sit',o);pic('sit',[x['im'] for x in o['k'][:2]],1.6)
    if 'sen' in A or AL:
        bg=wardset(True,False);CN=camera(74,8,262,(.40,.42,-.02));o=dict(k=[])
        for m,hd in(((.5,1.),) if T else ((0,0.),(.5,1.),(1.,1.),(0,1.))):
            D0=base('D',root=(.30,0,.27),rroot=(0,-140,0),neck=(4,-6,0),shL=(2,0,-12),elL=(-20,0,0),shR=(2,0,12),elR=(-20,0,0));iv=np.linalg.inv(rot(0,-140,0));DP=hands_(D0,R=((-.10,.33,.30),(.5,.75,.4),(.2,.9,.3)));r,Pd=doctor(DP);h=hpt(Pd,'R')
            bx=[(mv(q[0],rot(8,-140+20,0),h+np.array([-.075,.03,-.02])),)+q[1:] for q in tbx(.12,.17,.07)]
            sv=WHO['D'];WHO['D']=dict(WHO['S']);S0=base('D',root=(.34,0,-.31),rroot=(0,-42,0),neck=(6,8,0),shR=(2,0,12),elR=(-20,0,0),shL=(2,0,-12),elL=(-22,0,0));S1=dict(S0,neck=(15,8,0));r2,_=doctor(S1 if hd else S0);WHO['D']=sv;r2=[q[:4]+(q[4].replace('D','S') if q[4].endswith('D') else q[4]+'S',) for q in r2]
            d=shoto(bg+r+bx+r2,CN,(('fskinD',dict(brow=.8,mouth=m if not hd else 0)),('fskinS',dict(brow=.2,mouth=m if hd else 0))));x=slim(d);o['k'].append(x);print('sen',time.time()-t0,flush=True)
        save('sen',o);pic('sen',[x['im'] for x in o['k'][:2]],1.6)
    if 'std' in A or AL:
        HB_=[q for q in WD_.hbed() if q[4] not in('pole','ivb')];o={};d=shoto(HB_+patient(dict(MANP,neck=(8,-40,4))),C1,(('skin',dict(smile=1,brow=.3)),));o['bed']=slim(d);d2=shoto(HB_+patient(dict(MANP,neck=(8,-40,4))),C1,(('skin',dict(smile=0,brow=.3,o=.05)),));o['bedz']=slim(d2)
        Q_=dict(sc=1.,sx=.92,twL=0.,twR=0.,root=(0,0,0),rroot=(0,0,0),waist=(6,0,0),neck=(12,0,6),shL=(4,0,-9),shR=(4,0,9),elL=(-14,0,0),elR=(-14,0,0));CT=camera(-14,8,236,(0,-.0,0));L=[(q[0],q[1],{'skin':SKH,'hair':K_['aub'][:3].repeat(4,0)[:11],'brow':K_['dark'],'hslv':K_['scr'],'tee':K_['scr'],'htrou':K_['scr']}.get(q[4],q[2]),q[3],q[4]) for q in patient(Q_,False)];TT=[q for q in L if q[4]=='tee'][0];fc=np.asarray(TT[0].faces);xk=np.abs(TT[1][fc][...,0].mean(1))>.085;L=[q for q in L if q[4]!='tee']+[(trimesh.Trimesh(TT[0].vertices,fc[xk],process=False),TT[1],EN.COAT,'cloth','tee'),(trimesh.Trimesh(TT[0].vertices,fc[~xk],process=False),TT[1],K_['scr'],'cloth','tee2')];L=[q if q[4]!='hslv' else q[:2]+(EN.COAT,)+q[3:] for q in L]+[pose('h_boot',Q_,K_['dark'],'x','boot'),EN.coat(Q_)]
        ob=stub;globals()['stub']=lambda i,d,p:i
        import oset;oset.stub=lambda i,d,p:i;d=shoto(L,CT,(('skin',dict(brow=.8,o=.55)),));oset.stub=ob;o['doc']=slim(d)
        for k in o:o[k]['im'][~o[k]['m']]=0
        save('std',o);pic('std',[o['bed']['im'],o['doc']['im']],1.4)
