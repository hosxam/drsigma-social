"""she walks (8 frames, side on, school bag on her back); the school corridor and the bus stop as long strips; her glass outline with airway"""
from bk_her import *
import organ
PLW_=[((-1.9,2.6,2.2),2.1,.35),((1.5,1.8,1.6),.9,.3),((9,9,9),.01,0.)]
def pack_(P):
    f=poser(dict(P,shL=(0,0,0),shR=(0,0,0)));b=rbox(-.135,.135,.17,.49,-.31,-.13,.045,5);p=rbox(-.10,.10,.19,.32,-.345,-.29,.02,4);st=cat(*[tube(np.array([(s*.10,.20,-.14),(s*.150,.30,.03),(s*.135,.42,.135),(s*.115,.52,.115),(s*.10,.585,.0),(s*.095,.52,-.13)]),np.full(6,.011),np.full(6,.016),8) for s in(-1,1)])
    R=[]
    for m,pl,n in((b,K.HIJ[1:7],'bag'),(p,K.NAV,'bgp')):v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(f(v,'b_tee'),m.faces,process=False),v,pl,'cloth',n))
    return R
def wpose(ph):
    w=2*np.pi*ph;sL,sR=np.sin(w),np.sin(w+np.pi);kn=lambda a:5+34*max(0,np.sin(a+2.2))**1.6
    return dict(root=(0,FLR+.880+.010*np.cos(2*w),0),rroot=(3,0,0),waist=(3,4*sL,0),neck=(2,-3*sL,0),hipL=(-6-24*sL,0,-2),hipR=(-6-24*sR,0,2),knL=(kn(w),0,0),knR=(kn(w+np.pi),0,0),anL=(-4+6*sL,0,0),anR=(-4+6*sR,0,0),shL=(4+20*sL,0,-12),shR=(4+20*sR,0,12),elL=(-24+8*sL,0,0),elR=(-24+8*sR,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
CWK=camera(-62,5,232,(0,.30,0));CFR=camera(0,0,1,(0,0,0))
def walk(ph,ao_,o=1.):
    P=wpose(ph);return shotx(lady1(P)+pack_(P),CWK,[('fskin',dict(o=o,brow=.4))],aon=ao_,w=300,h=440,pls=PLW_)
def strip(parts,w,h,ppm,cen,pitch=5,ao_=8,pls=None):
    return shotx(parts,camera(0,pitch,ppm,cen),[],aon=ao_,w=w,h=h,pls=pls or [((-2.2,2.9,2.4),2.6,.35),((9,9,9),.01,0.),((2.6,1.2,1.6),1.5,.2)])
def corridor():
    P=[];T=.36
    P+=[V(K.STL[:7],BX(-5,5,FLR-.06,FLR-.005,-1.2,3),'x','grout')]
    for q in(0,1):P.append(V(K.FLO if q else K.DADO,cat(*[BX(i*T+.004,(i+1)*T-.004,FLR-.02,FLR,k*T+.004,(k+1)*T-.004) for i in range(-13,14) for k in range(-3,7) if (i+k)%2==q]),'gloss','t%d'%q))
    P+=[V(K.LEM,BX(-5,5,.02,3,-.92,-.80),'wall','wall'),V(K.DADO,BX(-5,5,FLR,.02,-.92,-.80),'wall','dd'),V(K.COAT,cat(BX(-5,5,1.48,1.54,-.80,-.77),BX(-5,5,FLR,FLR+.08,-.80,-.78)),'x','rl')]
    x=-4.4;i=0
    while x<4.4:
        if i%9 in(4,5,6):
            if i%9==4:P+=[V(K.WOOD,BX(x+.06,x+.86,FLR,1.30,-.80,-.76),'wood3','door%d'%i),V(K.COAT,cat(BX(x,x+.06,FLR,1.36,-.80,-.74),BX(x+.86,x+.92,FLR,1.36,-.80,-.74),BX(x,x+.92,1.30,1.36,-.80,-.74)),'x','dfr%d'%i),V(hx('5a9ac0 7ab8da 9cd2ec c4e6f6 f4fbfe'),BX(x+.30,x+.62,.55,1.08,-.762,-.755),'flatc','gl%d'%i),V(K.STL,ball((x+.78,.22,-.73),(.03,.03,.03)),'gloss','kn%d'%i)]
        else:
            c=(K.MINT,K.MINT,K.TUN)[i%3];P+=[V(c,rbox(x+.01,x+.30,FLR+.08,1.22,-.80,-.56,.012,3),'x','lk%d'%i),V(K.STL[:6],cat(*[BX(x+.08,x+.23,y,y+.014,-.562,-.554) for y in(1.06,1.10,1.14,.10,.06)]),'x','sl%d'%i),V(K.STL,rbox(x+.235,x+.262,.38,.50,-.57,-.54,.006,2),'gloss','hd%d'%i)]
        x+=.31;i+=1
    return P
def busstop():
    YB=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff');P=[V(hx('12141e 1c202c 282e3c 363e4e 465062 586478 6e7a8e 8892a4 a6aebc c6ccd6 e6eaee'),BX(-5,5,FLR-.12,FLR-.10,-.55,3),'wall','road'),V(K.FLO,cat(*[BX(i*.5+.006,(i+1)*.5-.006,FLR-.1,FLR,.02,3) for i in range(-10,10)]),'wall','pave'),V(K.COAT,BX(-5,5,FLR-.12,FLR+.005,-.06,.02),'x','kerb')]
    x0,x1=-2.2,1.05;z0,z1=-1.6,-.30;P.append(V(YB,rbox(x0,x1,-.32,1.72,z0,z1,.09,5),'x','bus'));P.append(V(K.STL[:5],cat(BX(x0,x1,-.10,-.06,z1,z1+.012),BX(x0,x1,.42,.46,z1,z1+.012),BX(x0+.05,x1-.05,-.42,-.30,z0,z1-.03)),'x','bline'))
    W_=[(x0+.10+i*.42,x0+.46+i*.42) for i in range(5)];P.append(V(K.STL[:4],cat(*[BX(a-.02,b+.02,.62,1.30,z1,z1+.010) for a,b in W_],BX(.14,.84,-.30,1.42,z1,z1+.010)),'x','wfr'));P.append(V(hx('0c2438 143a54 205272 2e6c90 468cac 6aaec6 98cede c8e8f0'),cat(*[BX(a,b,.65,1.27,z1+.008,z1+.016) for a,b in W_]),'gloss','win'))
    P.append(V(hx('0a1420 101f30 182c42 22384f 2e4860'),BX(.18,.80,-.28,1.38,z1+.008,z1+.013),'x','open'));P.append(V(YB[1:6],cat(BX(.20,.78,-.26,-.16,z1-.05,z1+.03),BX(.26,.74,-.10,-.02,z1+.012,z1+.02)),'x','step'));P.append(V(K.LEM,cyl((.70,.0,z1+.03),(.70,.90,z1+.03),.014),'gloss','rail'))
    for a in(-1.75,-.35):P+=[V(K.STL[:4],cyl((a,-.37,z1-.12),(a,-.37,z1+.03),.225,40),'x','ty%.1f'%a),V(K.STL,cyl((a,-.37,z1+.0),(a,-.37,z1+.045),.11,30),'gloss','hub%.1f'%a)]
    P.append(V(K.MINT,cat(rbox(x1-.07,x1+.015,.05,.20,z1-.25,z1-.05,.02,3)),'gloss','lamp'))
    P+=[V(K.STL,cyl((1.75,FLR,-.02),(1.75,1.72,-.02),.026),'gloss','pole'),V(K.DADO,rbox(1.52,1.98,1.30,1.74,-.045,.005,.03,3),'x','sign')]
    P.append(V(YB,cat(rbox(1.60,1.90,1.45,1.62,.004,.012,.004,2)),'x','sgb'));P.append(V(K.STL[:3],cat(*[cyl((q,1.45,.0),(q,1.45,.018),.028,20) for q in(1.67,1.83)],*[BX(1.63+i*.066,1.685+i*.066,1.53,1.59,.01,.016) for i in range(4)]),'x','sgw'))
    return P
def glass_():
    w,h,ppm,cen=300,520,520,(0,.555,0);o={};cam=camera(0,0,ppm,cen);o['rim'],o['sm'],o['sv']=glass(cam,w,h);L=dict(w=w,h=h,ext=h/ppm,cen=cen,yaw=0,pitch=0)
    LU=hx('2a0c20 4a1832 6e2a46 94435c b6626f d28486 e6a6a0 f4c6ba fce2d6 fff4ec ffffff');organ._C['airw']=[(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*.0012,m.faces,process=False)) for n,m in organ._load('lung') if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment',n)]
    o['lung']=pk(sprite([('lung','(?i)segment',LU,'lung')],aon=14,**L));o['tree']=pk(sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('airw','.',hx('0c2c34 144650 20666e 34888c 54a8a6 7cc4bc a6dcd0 cceee4 eafaf4 ffffff'),'cartilage')],aon=10,edge=.006,**L));o['lar']=pk(sprite([('larynx','.','cart','cartilage')],aon=8,**L))
    for k in('lung','tree','lar'):
        for j in('P','pid','names'):o[k].pop(j)
    v=np.concatenate([np.asarray(m.vertices) for _,m in organ._load('trachea')]);o['tr']=[tuple(float(a) for a in ((x-cen[0])*ppm+w/2,h/2-(y-cen[1])*ppm)) for x,y in((v[:,0].mean(),v[:,1].max()),(v[:,0].mean(),v[:,1].min()))];return o
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;a_=3 if q else 10
    if 'walk' in A:L=[walk(k/8,a_) for k in((0,2,4,6) if q else range(8))];save('walk',L)
    if 'cor' in A:save('cor',[strip(corridor(),900,520,190,(0,.42,0),6,a_)])
    if 'bus' in A:save('bus',[strip(busstop(),620,520,166,(-.15,.62,0),6,a_)])
    if 'glass' in A:
        o=glass_();dump('glass',o);im=np.zeros((520,300,3))+np.array([10,34,44]);im[o['sm']]=[20,70,84];k=o['lung']['m'];im[k]=o['lung']['im'][k]*.7
        for n in('tree','lar'):k=o[n]['m'];im[k]=o[n]['im'][k]
        r=o['rim'][...,None];im=im*(1-.75*r)+np.array([180,255,230])*.75*r;print(o['tr']);cv2.imwrite(TT+'glass.png',im.clip(0,255).astype(np.uint8)[...,::-1])
