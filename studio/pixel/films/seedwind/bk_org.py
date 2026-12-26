"""seedwind insides: the whole open belly (liver, bowel, womb, tubes, ovaries) in one body frame, a close tube end with the growth, a loop near by, loose clumps of cells. real meshes"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
from anat import *
import time;t0=time.time();HERE='/home/claude/px/vid/seedwind/';A_=HERE+'a/'
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
SB=hx('3a0a1c 641630 94283e bc4048 d85e58 ec7e6c f8a084 ffc2a2 ffdec2 fff0e2 ffffff');CO=hx('240a18 46142a 6e243a 943c48 b45a58 cc7a6a e09a82 f0ba9e fad6be ffecde ffffff')
GR=hx('3a1e08 6a3a0c 9c6212 c88c1e e4b034 f4cc54 fce07c fff0a8 fff9d4 ffffff ffffff')
def bowel(v):
    """bowel lifted clear of the womb, sigmoid resting behind it, as in a cut-away"""
    v=np.array(v,float);v[:,1]+=.030*sm(v[:,1],.085,.17)+.006;v[:,2]-=.150*sm(.165-v[:,1],0,.05);return v
def small(v):v=np.array(v,float);v[:,1]=v[:,1]+.040-.10*(v[:,1]-.10)*(v[:,1]<.36);return v
_ov=ovary
def ovary(s):                                            # past the change of life: small
    m=_ov(s);c=np.asarray(m.vertices).mean(0);return trimesh.Trimesh((np.asarray(m.vertices)-c)*.80+c,m.faces,process=False)
import anat;anat.ovary=ovary
def growth(g,seed=4):
    """a small knobbly growth on the open end of her left tube, touching the ovary"""
    P=tpath(1);c=P[-1]*.62+np.array([.005+.0555,.0705,-.026])*.38+np.array([.001,-.001,.010]);r=np.random.default_rng(seed);o=[]
    for i in range(26):
        d=r.standard_normal(3);d/=np.linalg.norm(d);d[2]=abs(d[2])*.8;q=np.clip(g*1.5-i/52,0,1)
        if q<=.03:continue
        R=(.0032+.0022*r.random())*q;o.append(sph(c+d*np.array([.0088,.0075,.0055])*(.35+.65*g)*r.uniform(.5,1.),(R,R*.95,R),0,2,.04,i))
    return trimesh.util.concatenate(o) if o else None,c
def lay(g=0.):
    L=layers(0.);m,c=growth(g)
    if m is not None:O._C['gro']=[('gro',m)];L=L+[('gro','.',GR,'lobe')]
    return L,c
BW=[('colon','caecum|ileocecal|ascending|transverse|flex|descending|append',CO,'haustra',bowel),('colon','sigmoid|rectum',CO,'haustra',bowel),('sbowel','jejunum|ileum',SB,'wet',small)]
LV=[('liver','capsule|surface|segment|lobe',P_['liver'],'lobe',bowel)]
K=lambda d,z=True:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),**(dict(z=d['P'][...,2].astype(np.float16)) if z else {}))
px=lambda d,q:[float(a) for a in d['pix'](np.array(q,float))]
def clump(n,seed,R=.0055):
    r=np.random.default_rng(seed);C=[np.zeros(3)]
    while len(C)<n:
        B_=[]
        for _ in range(60):
            d=r.standard_normal(3);d/=np.linalg.norm(d);c=C[r.integers(len(C))]+d*R*1.45
            if min(np.linalg.norm(c-q) for q in C)>R*1.25:B_.append(c)
        if B_:C.append(min(B_,key=lambda c:np.linalg.norm(c-np.mean(C,0))))
    C=np.array(C)-np.mean(C,0);return trimesh.util.concatenate([sph(c,(R*r.uniform(.9,1.1),)*3,0,3,.05,i+seed) for i,c in enumerate(C)])
if __name__=='__main__':
    A=sys.argv[1:];q=8 if 'q' in A else 18;S=[]
    if 'wide' in A:
        V=dict(cen=[.008,.235,0],ext=.70,yaw=0,pitch=0);L,c=lay(0.);d=sprite(LV+BW+L,300,520,aon=q,**V);o=K(d);o['c']=px(d,c);o['b']=K(sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],300,520,aon=10,**V),0)
        L,c=lay(.8);e=sprite(LV+BW+L,300,520,aon=q,**V);o['g']=K(e,0);dump_=o;pickle.dump(o,open(A_+'wide.pkl','wb'));S+=[d,e];print('wide',o['c'],time.time()-t0,flush=True)
    if 'tall' in A:
        V=dict(cen=[.008,.215,0],ext=.44,yaw=0,pitch=0);L,c=lay(0.);d=sprite(LV+BW+L,560,880,aon=q,aol=.02,**V);o=K(d,0);o['c']=px(d,c);o['w']=px(d,[.005,.075,-.03]);o['ov']=[px(d,[.005+s*.0555,.0705,-.026]) for s in(1,-1)];o['b']=K(sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],560,880,aon=10,**V),0);pickle.dump(o,open(A_+'tall.pkl','wb'));cv2.imwrite(HERE+'t/tall.png',np.where(d['m'][...,None],d['im'],np.uint8([30,50,60]))[...,::-1]);print('tall',o['w'],o['ov'],time.time()-t0,flush=True)
    if 'end' in A:
        V=dict(cen=[.060,.080,-.02],ext=.085*520/300,yaw=0,pitch=0);o=[]
        for g in((0,.5,1.) if q<10 else np.linspace(0,1,8)):L,c=lay(g);d=sprite(L,300,520,aon=q,aol=.012,**V);o.append(K(d,0));o[-1]['c']=px(d,c);print('end',time.time()-t0,flush=True)
        pickle.dump(o,open(A_+'end.pkl','wb'));S+=[o[0],o[-1]]
    if 'loop' in A:
        V=dict(cen=[.030,.225,.05],ext=.135*520/300,yaw=0,pitch=0);d=sprite([BW[2]],300,520,aon=q,aol=.02,**V);pickle.dump(K(d),open(A_+'loop.pkl','wb'));S.append(d)
    if 'cl' in A:
        o={}
        for n,k in((1,4),(4,6),(7,8),(22,10)):
            o[n]=[]
            for i in range(6 if n<22 else 5):
                m=clump(n,n) if n<22 else clump(6+6*i,3);O._C['clu']=[('clu',m)];ext=.036 if n<22 else .060;d=sprite([('clu','.',GR,'lobe')],90 if n<22 else 130,90 if n<22 else 130,ext=ext,cen=(0,0,0),yaw=60*i if n<22 else 20,pitch=25*(n<22),aon=12,aol=.01,edge=.003);o[n].append(dict(im=d['im'],m=d['m']))
        pickle.dump(o,open(A_+'cl.pkl','wb'));S+=[o[7][0],o[4][1],o[22][1],o[22][4]];print('cl',time.time()-t0)
    if S:
        h=520;z=[]
        for d in S:a=np.where(d['m'][...,None],d['im'],np.uint8([30,50,60]));z.append(np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))))
        cv2.imwrite(HERE+'t/org.png',np.concatenate(z,1)[...,::-1])
