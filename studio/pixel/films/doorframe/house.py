"""his hallway: apricot walls, indigo door frames, star tiles; the man in a green polo shirt"""
import sys;sys.path.insert(0,'/home/claude/px/vid/doorframe')
from pset import *
import room as _R
APR=hx('3a1610 5e2818 843e22 a8582e c6743e dc9254 ecae72 f6c792 fbdcb2 feedd2 fffaee')
IND=hx('080a26 0e123c 161c56 202a74 2c3c92 3c52ae 5470c4 7692d6 9eb6e6 c6d8f4 f0f6ff')
TER=hx('24100e 421c16 622c20 82402c a0563a b86e4c cc8864 dea482 ecc0a4 f6dcc8 fff4ea')
GRN_=hx('041a12 08301f 0e4a2e 166440 208054 34986a 54b084 7cc6a0 a6dabe d0eedc f6fff8')
DEN=hx('0a0e1c 121a30 1c2846 28395e 384c78 4c6290 667ca6 869abc a8b8d2 ccd6e6 f2f6fc')
IVO=hx('4a3a30 6c5646 8e745e ae9478 c8b096 dac8b0 e8dac8 f4ecde fcf8f0 ffffff ffffff')
SKH=hx('2c1010 4e2018 743524 9a4c32 b86845 d08860 e2a680 f0c2a0 f8dabe ffeede ffffff')
HRH=hx('08060a 100c10 1a1418 261e22 342a2e 443a3e 584e52 706668 8c8486 b0aaaa dcd8d8')
FY=FL0;DW2=.43;DH=1.17
def hall(back=True):
    """cross wall at z=0 with one doorway; the room behind"""
    P=[]
    if back:
        P.append((cat(BX(-2.6,2.6,FY-.04,FY,-2.7,2.6)),None,TER,'floor','floor'))
        P.append((BX(-2.6,2.6,FY,2.4,-2.75,-2.7),None,IND[1:],'wall','far'))
        P.append((cat(rbox(-.52,.30,.28,1.36,-2.70,-2.64,.012,2)),None,IVO,'x','wfr'));P.append((cat(BX(-.46,-.13,.34,1.30,-2.64,-2.63),BX(-.09,.24,.34,1.30,-2.64,-2.63)),None,PC['blue'],'x','win'))
        P.append((cat(lathe([(.001,0),(.13,0),(.17,.30),(.18,.30),(.18,.34),(.001,.33)],26,None,(.62,FY,-2.3))),None,TER,'x','pot'));r=np.random.default_rng(3);lv=[]
        for i in range(22):
            a=r.uniform(0,6.28);l=r.uniform(.4,.9);e=np.array([.62+l*.42*math.cos(a),FY+.35+l*1.1,-2.3+l*.42*math.sin(a)]);lv+=[cyl((.62,FY+.3,-2.3),tuple(e),.010,5),ball(tuple(e),(.10,.045,.08))]
        P.append((cat(*lv),None,PC['green'],'x','leaf'))
    w=DW2+.10
    P.append((cat(BX(-2.6,-w,-.02,2.4,-.10,0),BX(w,2.6,-.02,2.4,-.10,0),BX(-w,w,DH+.09,2.4,-.10,0)),None,APR,'wall','wall'))
    P.append((cat(BX(-2.6,-w,FY,-.02,-.10,.006),BX(w,2.6,FY,-.02,-.10,.006)),None,PC['teal'],'zel','dado'));P.append((cat(BX(-2.6,-w,-.03,.02,-.02,.03),BX(w,2.6,-.03,.02,-.02,.03)),None,IVO,'x','rail'));P.append((cat(BX(-2.6,-w,FY,FY+.10,0,.025),BX(w,2.6,FY,FY+.10,0,.025)),None,IND,'x','skirt'))
    return P
def frame_door(dx=0.):
    w=DW2;f=lambda x0,x1,y0,y1,z0,z1:rbox(x0+dx,x1+dx,y0,y1,z0,z1,.012,3)
    return [(cat(f(-w-.115,-w,FY,DH+.10,-.13,.045),f(w,w+.115,FY,DH+.10,-.13,.045),f(-w-.115,w+.115,DH-.01,DH+.105,-.13,.045),f(-w-.085,-w-.030,FY+.04,DH+.07,.035,.062),f(w+.030,w+.085,FY+.04,DH+.07,.035,.062)),None,IVO,'x','frame')]
_h=RAW['h_hair'];_v=np.asarray(_h.vertices)-np.asarray(_h.vertex_normals)*.0040;_c0=_v[np.asarray(_h.faces)].mean(1);_ph=np.degrees(np.arctan2(np.abs(_c0[:,0]),_c0[:,2]));_hl=np.interp(_ph,[0,18,34,48,60,74,86,100,130,180],[.872,.875,.880,.868,.842,.812,.815,.835,.800,.780])
_q=trimesh.Trimesh(_v,np.asarray(_h.faces)[_c0[:,1]>_hl],process=False);_q.remove_unreferenced_vertices();RAW['mhair']=_q
TW=60.
def man_(P):
    P=dict(dict(sc=1.,sx=.93,twL=TW,twR=TW,root=(0,0,0),rroot=(0,0,0)),**P);return [pose('h_skinc',P,SKH,'skin','skin'),pose_h('mhair',P,HRH),pose('h_brow',P,HRH,'x','brow'),pose('b_tee',P,GRN_,'cloth','tee'),pose('h_trou',P,DEN,'cloth','trou'),pose('h_boot',P,PC['tyre'],'x','shoe')]
def pose_h(n,P,pal):m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'h_hair'),m.faces,process=False),v,pal,'hair','hair')
CH=camera(-13,7,262,(-.09,.30,0.));PLH=[((-2.2,2.0,2.6),3.4,.30),((-.1,.9,-2.2),1.7,.25)]
def finh(d,mood=None):
    L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);e=d['e'];a=pal_(d,.02+.66*d['v']+.15*np.minimum(L0,1)+.10*L1);a=a*(np.array((.74,.68,.76))+q8(L0)*np.array((.42,.36,.20))+q8(L1)*np.array((.26,.30,.44)));a[e]=a[e]*.12+np.array([12,5,16]);nm=np.array(d['names']+['']);p=nm[d['pid']];im=a.copy();h,w=p.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    k=p=='win';
    if k.any():yy,xx=np.nonzero(k);v=(yy-yy.min())/max(1,np.ptp(yy));pal=hx('5fb4e6 8ed0ee c2e8f0 f4f0d0 fbd89c').astype(float);im[yy,xx]=pal[np.clip(np.floor(v*4.4+bb[yy,xx]*.9+.4),0,4).astype(int)]
    A=d['A'];k=p=='dado'
    if k.any():   # hand-cut tiles
        u=A[...,0]/.115;v=(A[...,1]-FY)/.115;fu,fv=np.abs(u-np.round(u)),np.abs(v-np.round(v));g=(np.minimum(fu,fv)<.055);dia=(fu+fv);c=(np.floor(u+.5)+np.floor(v+.5))%2;lum=np.clip(.40+.55*d['v']+.15*L0,0,.99)
        for q_,pl in((np.ones_like(g),PC['teal']),(dia<.33,IVO),((dia<.33)&(dia<.17),PC['oran']),((dia>=.33)&(dia>.80),IND)):q=k&q_;im[q]=pl[np.clip(np.floor(lum*11+bb*.8),0,10).astype(int)][q]
        im[k&g]=(im*.45+np.array([20,30,40])*.4)[k&g]
        im[k&e]=(12,8,20)
    k=p=='floor'
    if k.any():
        u=A[...,0]/.30;v=A[...,2]/.30;fu,fv=np.abs(u-np.round(u)),np.abs(v-np.round(v));lum=np.clip(.22+.55*d['v']+.22*L0+.15*L1,0,.99);st=np.minimum(np.maximum(fu,fv),(fu+fv)*.72)
        for q_,pl in((np.ones_like(st),TER),(st<.27,IVO),(st<.16,IND)):q=k&(q_>0);im[q]=pl[np.clip(np.floor(lum*11+bb*.8),0,10).astype(int)][q]
        q=k&((np.abs(fu-.5)<.03)|(np.abs(fv-.5)<.03));im[q]*=.6
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],z=d['z'].astype(np.float32))
def sman(P,cam=CH,w=300,h=520,aon=8,**kw):
    d=render(man_(P),cam,w=w,h=h,aon=aon,aol=.25,edge=.02,pls=PLH);paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='skin');sk=np.array(d['names']+[''])[d['pid']]
    # short clipped hair with grey at the sides
    r=np.random.default_rng(5);hr=sk=='hair';n=r.random(hr.shape);v=np.clip(.10+.50*d['v']+.22*gaussian_filter(r.standard_normal(hr.shape),(1.2,.5))/.32,0,.99);d['ovm'][hr]=True;d['ovc'][hr]=HRH[(v*9).astype(int)][hr];k=hr&(d['A'][...,1]<.838)&(n<.5);d['ovc'][k]=HRH[8]
    fr=cv2.dilate(hr.astype(np.uint8),np.ones((3,3)))>0;k=(sk=='skin')&fr&(n<.5);d['ovm'][k]=True;d['ovc'][k]=HRH[2];return finh(d)
def over(a,b):
    """depth merge b over a"""
    k=b['m']&(b['z']>a['z']);im=a['im'].copy();im[k]=b['im'][k];return im
ease=lambda x:(lambda k:k*k*(3-2*k))(float(np.clip(x,0,1)))
_WK=WALKM
def WALKM(q):P=_WK(q);P['shL']=np.array(P['shL'])*np.array([.6,1,1])+np.array([0,0,-5]);P['shR']=np.array(P['shR'])*np.array([.6,1,1])+np.array([0,0,5]);P['elL']=(-24,0,0);P['elR']=(-24,0,0);return P
def hook(t):
    """t seconds from the first frame; thump at .30"""
    q=.05+t*1.05 if t<.30 else .365;W_=WALKM(q);z=-.56+1.75*min(t,.30);x=-.245
    P=dict(W_,root=(x,.0,z),rroot=(0,0,0))
    if t>=.30:
        u=t-.30;b=math.exp(-u*3.2)*min(1,u/.05);st=ease((u-.55)/.5);P=mix(P,dict(neck=(4,0,0),shL=(2,0,-17),shR=(2,0,17),elL=(-14,0,0),elR=(-14,0,0),knL=(3,0,0),knR=(3,0,0),root=(x,0,z),rroot=(0,0,0)),st)
        P['rroot']=(-7*b,-34*b-6*(1-st),-7*b);P['root']=(x+.075*b+.10*st,-.0,z-.17*b-.04*st);P['neck']=(4-10*b,26*b-46*ease((u-.75)/.35),-15*b);P['shR']=np.array(P['shR'])+np.array([22,0,-20])*b;P['shL']=np.array(P['shL'])+np.array([-46,0,-34])*b;P['elL']=np.array(P['elL'])+np.array([-40,0,0])*b
    return P
def last(t):
    """2.5 s: looks left and right, then walks through the middle"""
    d=lambda a,b,c,e:ease((t-a)/(b-a))*(1-ease((t-c)/(e-c)));z=-1.02+.30*min(t,1.25)+1.02*max(0,t-1.25);sp=.42 if t<1.25 else 1.0;q=.42*min(t,1.25)+.72*max(0,t-1.25);W_=WALKM(q);W_=mix(dict(neck=(4,0,0),shL=(2,0,-17),shR=(2,0,17),elL=(-14,0,0),elR=(-14,0,0),hipL=(0,0,0),hipR=(0,0,0),knL=(3,0,0),knR=(3,0,0)),W_,.55 if t<1.25 else .55+.45*ease((t-1.25)/.3))
    P=dict(W_,root=(-.06+.06*ease(t),0,z),rroot=(0,0,0));P['neck']=(5,-58*d(.08,.34,.52,.78)+58*d(.62,.92,1.12,1.42),0);return P
if __name__=='__main__':
    A=sys.argv[1:]
    if 'bg' in A or 'test' in A:
        bg=finh(render(hall(),CH,aon=26,aol=.4,edge=.02,pls=PLH));fr=finh(render(frame_door(),CH,aon=16,aol=.3,edge=.02,pls=PLH));print('bg',time.time()-t0,flush=True)
        if 'bg' in A:pickle.dump(dict(bg=bg,fr=fr),open(A_+'hall.pkl','wb'))
    if 'test' in A:
        base=dict(im=over(bg,fr),z=np.maximum(bg['z'],fr['z']));o=[]
        for f,t,tw in((hook,.0,0),(hook,.0,60),(hook,.0,-60),(hook,.40,-60),(hook,1.6,60),(last,.45,60)):TW=tw;o.append(over(base,sman(f(t))));print(t,time.time()-t0,flush=True)
        cv2.imwrite(HERE+'t.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
    if 'seq' in A:
        for n,f,T in(('hook',hook,2.15),('last',last,2.75)):
            L=[]
            for i in range(int(T*15)+1):d=sman(f(i/15),o=1.,brow=(.4 if n=='hook' and i>4 else .05),mouth=.25 if n=='hook' and 4<i<12 else 0.);k=d['m'];ys,xs=np.nonzero(k);s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));L.append((s,d['im'][s],k[s],d['z'][s]))
            pickle.dump(L,open(A_+n+'.pkl','wb'));print(n,len(L),time.time()-t0,flush=True)
