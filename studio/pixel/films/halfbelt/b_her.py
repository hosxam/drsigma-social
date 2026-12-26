"""her, sixty-six (green scarf, violet dress): bust, close face with the nose tip, and standing with a hand on her LEFT ribs"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/hungryjaw')
O_='/home/claude/px/vid/halfbelt/';w=sys.argv[1];AO=5 if 't' in sys.argv else 14;t0=time.time()
if w=='face':
    import bk_her as B
    from bk_her import *
    GR=hx('04160e 08281a 0e402a 165a3c 207650 329268 50ac82 7cc4a0 a8dac0 d2eede f6fdf8');UN2=hx('020c08 061a12 0c2c1e 14402c 1e563c 2e6e50 46886a 66a286 90bca4 c0dacc ffffff');VI=hx('10082a 1c1044 2c1a64 402886 563aa8 7052c4 8e74d8 ae9ae6 ccbef0 e6def8 ffffff')
    H=dict(hj=GR,un=UN2,tu=VI,sk=S1,dots=None);o=dict(bust=bust('old',yaw=-10,pitch=3,ext=.545,cen=(-.004,.640,0),aon=AO,**H),near=bust('old',yaw=5,pitch=1,ext=.235,cen=(.002,.744,0),aon=AO,**H));PP=402.;hd=[]
    for wo,e in((.15,.85),(.5,.62),(.9,.38),(.9,.05)):
        d=bust('old',yaw=-9,pitch=6,ext=520/PP,cen=(-.006,.764,.06),aon=AO,**H);a=age(paint(d['im'],d['P'],d['face'],e,wo,(.0,-.05),1.,0.,0.),d['P'],d['face']);m=d['m']&(d['pid']<2);k=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);a[k]=(16,8,26);hd.append((np.clip(a*np.array([.97,.93,.92]),0,255).astype(np.uint8),m))
    pickle.dump(hd,open(O_+'a/head.pkl','wb'));pickle.dump(o,open(O_+'a/face.pkl','wb'))
    cv2.imwrite(O_+'t/face.png',np.concatenate([tst(d,lambda a:age(a,d['P'],d['face']),o=.75,worry=.5) for d in o.values()],1)[...,::-1])
if w=='stand':
    sys.path.insert(0,'/home/claude/px/vid/borrowedache')
    import ride as R
    from oldage import age
    from ride import *
    R.IVO=hx('04160e 08281a 0e402a 165a3c 207650 329268 50ac82 7cc4a0 a8dac0 d2eede f6fdf8');R.TEA=R.NAV=hx('10082a 1c1044 2c1a64 402886 563aa8 7052c4 8e74d8 ae9ae6 ccbef0 e6def8 ffffff')
    def gown():
        # a loose A-line dress as a plain loft: straight front, no body contour
        th=np.linspace(0,2*np.pi,120,endpoint=False);L_=[]
        for y in np.linspace(.605,-.62,110):
            rx=np.interp(y,[-.62,-.2,.1,.35,.50,.56,.605],[.36,.300,.250,.222,.212,.190,.120]);rz=np.interp(y,[-.62,-.2,.1,.35,.50,.56,.605],[.29,.235,.190,.166,.150,.128,.085]);lo=float(ss_(np.array(y),.38,-.30));f=(.012*np.sin(th*7+.6)+.006*np.sin(th*13+y*4))*lo+.0025*np.sin(th*5+y*30)
            q=2.3;L_.append(np.stack([(rx+f)*np.sign(np.sin(th))*np.abs(np.sin(th))**(2/q),np.full(120,y),(rz+f)*np.sign(np.cos(th))*np.abs(np.cos(th))**(2/q)-.012],1))
        return loft(L_)
    RAW['g_gown']=gown();_r0=rider
    def rider(P,*a):
        L=[q for q in _r0(P,False,False) if q[4] not in('tun','trou','top','fskin','hijab','bib')];tp=RAW['b_tee'];tc=tp.triangles_center;tq=trimesh.Trimesh(np.asarray(tp.vertices)+np.asarray(tp.vertex_normals)*.006,tp.faces[(tc[:,1]>.545)],process=False);L.append((trimesh.Trimesh(poser(dict(dict(sc=.93,sx=.84),**P))(np.asarray(tq.vertices,float),'b_tee'),tq.faces,process=False),np.asarray(tq.vertices,float),R.TEA,'cloth','yoke'));Z=dict(P);m=RAW['g_gown'];v=np.asarray(m.vertices,float);zz=(0,0,0);Z.update(shL=zz,shR=zz,elL=zz,elR=zz);L.append((trimesh.Trimesh(poser(dict(dict(sc=.93,sx=.84),**Z))(v,'f_gown'),m.faces,process=False),v,R.TEA,'cloth','gown'));return L
    def onedress(L,P):
        # gown, yoke and sleeves fused into one smooth garment: no seams between parts
        from scipy.ndimage import binary_closing,binary_fill_holes,gaussian_filter as gf3
        from skimage.measure import marching_cubes
        nm=('gown','yoke','m_slv');G=[q for q in L if q[4] in nm];print([q[4] for q in L]);s=.0042;pts=np.concatenate([trimesh.sample.sample_surface(q[0],500000,seed=1)[0] for q in G]);nk=trimesh.creation.icosphere(4);nk=np.asarray(poser(dict(dict(sc=.93,sx=.84),**P))(np.asarray(nk.vertices)*[.098,.062,.078]+[0,.612,-.012],'b_tee'));pts=np.concatenate([pts]+[nk.mean(0)+(nk-nk.mean(0))*k for k in np.linspace(.02,1,24)]);lo=pts.min(0)-.04;n=np.ceil((pts.max(0)+.04-lo)/s).astype(int);V=np.zeros(n,bool);V[tuple(((pts-lo)/s).astype(int).T)]=True;V=binary_closing(V,iterations=4)
        for i in range(n[1]):V[:,i]=binary_fill_holes(V[:,i])
        W_=V.copy()
        for k in range(1,9):W_|=np.roll(V,k,1)
        U_=W_.copy()
        for k in range(1,9):U_&=np.roll(W_,-k,1)
        V|=U_
        v,F,_,_=marching_cubes(gf3(V.astype(np.float32),1.7),.5,spacing=(s,)*3);v=v+lo;m=trimesh.Trimesh(v,F,process=False)
        if m.volume<0:m=trimesh.Trimesh(v,F[:,::-1],process=False)
        return [q for q in L if q[4] not in nm]+[(m,v,R.TEA,'cloth','gown')]
    P=dict(sc=.93,sx=.84,twL=0.,twR=0.,root=(0,0,0),rroot=(0,-16,0),waist=(3,0,4),neck=(8,10,6),shL=(2,0,-14),shR=(-10,0,14),elL=(-16,0,0),elR=(-34,0,0));RB_=(.120,.385,.185);o=[]
    if os.path.exists(O_+'a/pose.pkl'):P2=pickle.load(open(O_+'a/pose.pkl','rb'))
    else:P2=hold2(dict(P,waist=(8,0,7),neck=(16,14,8)),onP(dict(P,waist=(8,0,7)),RB_),'R',(1,.05,-.35),(-.35,-.05,-.95),dn=.12,pn=.12);pickle.dump(P2,open(O_+'a/pose.pkl','wb'))
    HD_=pickle.load(open(O_+'a/head.pkl','rb'));C=camera(0,2,470,(.0,.42,0));ks=('waist','neck','shR','elR')
    for u in ((1,) if AO==5 else (0,.35,.7,1.)):
        q=dict(P)
        for k in ks:q[k]=tuple(np.array(P[k],float)*(1-u)+np.array(P2[k],float)*u)
        q['twR']=P2['twR']*u;d=shot(onedress(rider(q,False,False),q),C,aon=AO,edge=.07,keep=(1,));nm0=d.pop('nm');I=d['im'];i_=I.astype(int);skc=d['m']&(i_[...,0]>i_[...,2]+15)&(i_.sum(-1)>150);skc=cv2.morphologyEx(skc.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));sk=cv2.dilate(skc,np.ones((5,5)))>0;dr=d['m']&(skc==0);dk=dr&(i_.sum(-1)<150);core=cv2.erode(cv2.morphologyEx(d['m'].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))),np.ones((9,9)))>0;cl_=cv2.morphologyEx(d['m'].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0;gap=cl_&~d['m']&(cv2.erode(cl_.astype(np.uint8),np.ones((3,3)))>0)&~sk;d['m']=d['m']|gap;dr=dr|gap;ln=(dk&core&~sk)|gap;ln=(cv2.dilate(ln.astype(np.uint8),np.ones((3,3)))>0)&dr&~sk;print('lines',int(dk.sum()),int(ln.sum()));from scipy.ndimage import distance_transform_edt as dte;ix=dte(ln|~dr,return_distances=False,return_indices=True);I[ln]=I[ix[0][ln],ix[1][ln]];f=poser(q);pj=lambda a:proj(C,f(np.array([a],float),'b_tee'))[0,:2];d['rib']=pj((.13,.44,.10));HX=proj(C,f(np.array([[0,.8095,.06]]),'f_skin'))[0,:2];d['hx']=HX
        for nm_,hh in(('im',HD_[min(2,int(u*2.01))]),('bl',HD_[3])):
            a=d['im'].copy() if nm_=='bl' else d['im'];M=np.float32([[1,0,HX[0]-150],[0,1,HX[1]-260]]);A2=cv2.warpAffine(hh[0],M,(300,520),flags=0);m2=cv2.warpAffine(hh[1].astype(np.uint8),M,(300,520),flags=0)>0
            if nm_=='bl':a=d0.copy()
            else:d0=d['im'].copy()
            a[m2]=A2[m2];d[nm_]=a
        d['m']=d['m']|m2;d['mid']=[pj((0,y,.12)) for y in(.60,.45,.30,.15,.0)];o.append(d);print(u,time.time()-t0,flush=True)
    pickle.dump(o,open(O_+'a/stand.pkl','wb'));L=[]
    for d in o:a=d['im'].copy();a[~d['m']]=(190,170,120);L.append(a)
    cv2.imwrite(O_+'t/stand.png',np.concatenate(L,1)[...,::-1])
