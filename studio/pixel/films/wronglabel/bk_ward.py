"""hospital bed, drip; her face large; her clothed chest for the breathing; props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/wronglabel')
from bk_her import *
import ward as WA
V_.update(apri=hx('10222e 1a3444 284a5e 3a6278 527c92 6e96aa 8eb0c0 aec8d4 cadde4 e2eef2 f8fcfe'),dado=hx('0c2a28 144240 205c58 307872 48948c 68aea4 8cc6bc b0dad2 d0ebe6 e8f6f3 fbfffe'),wine=PER,cur=hx('2c1a08 4a3010 6e4c1c 92692c b4883e d0a65a e4c27e f0d8a4 f8e8c8 fdf5e4 ffffff'))
PL_['peri']=hx('1c2c44 2c425e 425e7c 5e7c9a 7e9ab4 9eb6ca bccfdc d6e2ea eaf1f5 f8fbfd ffffff')
WA.V_=V_
def inbed(P):
    P=dict(dict(sc=.95,sx=.80,twL=30.,twR=-30.),**P);R=[pose('f_skin',P,SKH,'skin','fskin'),pose('f_hijab',P,EMR,'cloth','hijab'),armcut('h_skinc',P,SKH,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,PER,'cloth',lambda c:c[:,1]>-9),bibm(P,EMR,'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,PER,'cloth','top'));return R
def pump(x=.62,z=-.92):
    P=[(cat(cyl((x,-.72,z),(x,1.66,z),.014),cyl((x-.10,1.64,z),(x+.10,1.64,z),.010)),None,PL_['linen'],'gloss','pole')]
    P.append((rbox(x-.10,x+.10,.52,.86,z+.02,z+.16,.02,3),None,PC['blue'],'gloss','pump'));P.append((rbox(x-.075,x+.075,.70,.82,z+.155,z+.166,.006,2),None,P2['dark'],'x','lcd2'));P.append((cat(*[ball((x+a,.60,z+.165),(.016,.016,.008)) for a in(-.05,0,.05)]),None,PC['yel'],'gloss','btn'))
    P.append((rbox(x-.075,x+.075,1.24,1.58,z-.03,z+.03,.025,4),None,PL_['peri'],'gloss','ivb2'))
    pts=[(x,1.24,z),(x+.01,1.05,z+.03),(x,.86,z+.08)];pts2=[(x,.52,z+.09),(x-.03,.30,z+.16),(x-.14,.10,z+.40),(x-.30,.02,z+.62)]
    from scipy.interpolate import CubicSpline
    for p in(pts,pts2):u=np.linspace(0,1,len(p));c=CubicSpline(u,np.array(p))(np.linspace(0,1,22));P.append((cat(*[cyl(a,b,.008,6) for a,b in zip(c,c[1:])]),None,PC['green'],'gloss','line'))
    return P
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;a=4 if q else 12
    if 'bed' in A:
        base=WA.ward()+[p for p in WA.hbed() if p[4] not in('pole','ivb')]+pump();P=dict(WA.PRP,neck=(12,-46,4));Z=dict(P);qu=quilt(dict(dict(sc=.95,sx=.80),**P),-.14,arms=False);qu=[(cat(*[k[0] for k in qu if k[4]!='q_hem']),None,PC['teal'],'cloth','quilt'),([k for k in qu if k[4]=='q_hem'][0][0],None,PL_['linen'],'cloth','hem')]
        cam=camera(66,12,214,(.36,.46,-.62));o=[]
        for e,m,b in(((.55,.35,-.8),(1.,0.,.2)) if q else ((.55,.35,-.8),(.05,.2,-.6),(1.,0.,.2),(.05,0,.2))):o.append(flatv(WA.shot(base+inbed(P)+qu,cam,e=e,mouth=m,brow=b,aon=a),(1.05,.75,0)))
        pickle.dump(dict(o=o,bag=[float(v) for v in proj(cam,np.array([(.62,1.41,-.89)]))[0,:2]],pump=[float(v) for v in proj(cam,np.array([(.62,.76,-.75)]))[0,:2]]),open(A_+'bed.pkl','wb'));cv2.imwrite(HERE+'t/bed.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
    if 'chest' in A:
        P=dict(sc=.95,sx=.78,twL=110.,twR=-110.,**dict(ST,neck=(2,0,0)));cam=camera(0,2,520,(0,.36,0));d=snap_(HER(P),cam,aon=a,face=dict(mouth=.29,brow=-1.6,o=.7));o=[d];sv('chest',o);look(o,'chest.png',1.3)
    if 'face' in A:
        import geope;from geope import sprite,hijab,drape,fix,D
        from facepe import paint as fp
        def shape(v,n):
            v=np.array(v,float)
            if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.075*w)-.006
            return v
        geope.TUc=hx('03140e 07261a 0c3626 124a34 1c6046 2a785a 429274 62ac90 8cc6ae b8dece e0f2ea')
        d=fix(sprite([('skinf','.',SKH,'skin'),('hijab','.',EMR,'x'),(D+'tunic.glb','.',PER,'skin',drape)],300,520,ext=.42,cen=(-.004,.690,0),yaw=8,pitch=2,aon=a+4,deform=lambda v,n:shape(hijab(v,n),n)))
        o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));pickle.dump(o,open(A_+'face.pkl','wb'))
        W_=[dict(im=fp(o['im'],o['P'],o['face'],b,w,(0,0),1,0,s,0,f,pale=p,tired=t),m=o['m']) for b,w,s,f,p,t in((.9,.3,.5,.5,0,0),(.6,.9,0,0,.7,1.),(.9,0,.8,.4,0,0))];showim(W_,'t/face.png',1.2,(120,150,140))
