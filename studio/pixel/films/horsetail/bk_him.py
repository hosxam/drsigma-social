from ppl import *
from her_geo import BX,rbox,cyl
exec("from bk_room import chairm,PK")
def dump(n,o):pickle.dump(o,open(OUT+f'a/{n}.pkl','wb'));print(n,flush=True)
def pic(n,o,k=1):cv2.imwrite(OUT+f't/{n}.png',cv2.resize(np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([110,120,70])) for x in o],1),None,fx=k,fy=k,interpolation=0)[...,::-1])
YR=-52
SITB=dict(rroot=(0,YR,0),waist=(9,0,0),neck=(8,0,0),shL=(44,10,-18),elL=(-72,-46,0),shR=(-22,0,4),elR=(-40,34,0),hipL=(-84,0,-7),hipR=(-84,0,9),knL=(82,0,0),knR=(80,0,0),anL=(0,0,0),anR=(2,0,0))
STNB=dict(SITB,waist=(30,0,0),neck=(-8,0,0),shR=(-34,0,10),elR=(-26,20,0),hipL=(-46,0,-6),hipR=(-42,0,8),knL=(56,0,0),knR=(52,0,0),anL=(-12,0,0),anR=(-12,0,0))
UPB=dict(SITB,waist=(10,0,0),neck=(4,0,0),shR=(-4,0,10),elR=(-16,0,0),hipL=(-8,0,-5),hipR=(-4,0,6),knL=(12,0,0),knR=(8,0,0),anL=(-4,0,0),anR=(-4,0,0))
S0=at(SITB);f=me.poser(S0);v=np.asarray(O._C['h_trou'][0][1].vertices);q=f(v,'h_trou');k=(v[:,1]>-.30)&(v[:,1]<.05);ST_Y=float(np.percentile(q[k,1],2));hp=f(np.array([[0,.0,-.02]]),'h_x')[0];print('seat',ST_Y,hp)
a_=math.radians(YR);CX,CZ=hp[0]+.06*math.sin(a_),hp[2]+.06*math.cos(a_);SY=ST_Y+.012
s_,l_=chairm(SY,CX,CZ,YR)
reg('b_cs',s_);reg('b_cl',l_);CH=[('b_cs','.',PK['ch'],'cartilage'),('b_cl','.',PK['st'],'cartilage')]
def mixs(P,Q,k):return at(mix(P,Q,k))
K=dict(aon=10,**CAM)
TPT=dict(back=(.03,.10,-.115))
def S(P,sm=-.8,**k):
    a=dict(K);a.update(k);d=spr(HIM+CH,P,beard=False,SM=sm,**a);v=d['view'];q=(me.poser(P)(np.array([[.03,.10,-.12]]),'h_tee')[0]-v['c'])@v['R'].T;d['bk']=(float(q[0]*v['s']+v['w']/2),float(v['h']/2-q[1]*v['s']));d.pop('pid');return d
if __name__=='__main__':
    A=sys.argv[1:]
    if 'test' in A:pic('him',[S(at(UPB),aon=5),S(at(STNB),aon=5),S(at(SITB),aon=5)])
    if 'sit' in A:o=[S(at(mix(STNB,SITB,k))) for k in np.linspace(0,1,8)];dump('sit',o);pic('sit',o[::3])
    if 'idle' in A:
        o=[]
        for i in range(4):
            a=2*math.pi*i/4;o.append(S(at(dict(SITB,waist=(9+1.2*math.cos(a),0,0),neck=(8-1.2*math.cos(a),1.5*math.sin(a),0)))))
        for i in range(4):
            a=2*math.pi*i/4;o.append(S(at(dict(SITB,waist=(12+1.2*math.cos(a),0,0),neck=(20-1.2*math.cos(a),-16,0),shR=(-26,0,2))),-.5,open=.55))
        dump('idle',o);pic('idle',o[::4])
    if 'weak' in A:
        W=dict(SITB,waist=(34,0,-4),neck=(10,0,0),shL=(-52,0,-30),elL=(-34,0,0),shR=(-40,0,30),elR=(-30,0,0),hipL=(-62,0,-3),hipR=(-52,0,12),knL=(92,0,0),knR=(74,0,0),anL=(-26,0,0),anR=(-18,0,0));U=dict(UPB,shL=(0,0,-16),elL=(-18,0,0));o=[S(at(mix(U,W,k))) for k in np.linspace(0,1,9)];dump('weak',o);pic('weak',o[::4])
    if 'ghost' in A:
        G=dict(yaw=180,pitch=2,w=300,h=520,ext=2.05,cen=(0,-.02,0));o=[]
        P=me.gr(dict(ST,hipL=(0,0,-3),hipR=(0,0,3)));d=spr(HIM,P,aon=12,**G);v=d['view'];f=me.poser(P);pr=lambda q:tuple(float(x) for x in (((f(np.array([q],float),'h_trou')[0]-v['c'])@v['R'].T)[:2]*v['s']*np.array([1,-1])+np.array([150,260])))
        d['P']={a:pr(q) for a,q in dict(top=(0,.30,-.09),end=(0,.20,-.09),sac=(0,.10,-.10),hL=(.085,.0,-.05),hR=(-.085,.0,-.05),kL=(.125,-.42,-.03),kR=(-.125,-.42,-.03),fL=(.165,-.83,-.03),fR=(-.165,-.83,-.03),seat=(0,-.035,-.11),bl=(0,.04,.05)).items()};d.pop('pid');dump('ghost',d);pic('ghost',[d])
    if 'scan' in A:
        s=open('/home/claude/px/vid/greyhairs/bk_ppl.py').read();exec(s[s.index('def gantry'):s.index('def scanner')])
        g,r=gantry();reg('b_gan',g);reg('b_rin',r);reg('b_ped',rbox(-.20,.20,-.95,-.27,.75,1.6,.05,4));o=[]
        W_=hx('3a3444 544c60 746a80 948aa0 b2a8ba ccc4d0 e0dae2 f0ecf0 fcfafa ffffff ffffff');Oc=PK['ch']
        for z in np.linspace(1.65,.50,9):
            P=dict(rroot=(-90,0,0),root=(0,-.09,z),neck=(6,0,0),shL=(0,0,-10),shR=(0,0,10),elL=(-6,0,0),elR=(-6,0,0));reg('b_tab',rbox(-.24,.24,-.27,-.20,z-1.05,z+1.0,.03,4))
            d=spr(HIM+[('b_gan','.',W_,'cartilage'),('b_rin','.',Oc,'x'),('b_tab','.',Oc,'x'),('b_ped','.',W_,'x')],P,beard=False,aon=10,yaw=30,pitch=20,w=300,h=520,ext=2.9,cen=(.0,-.10,.55));d.pop('pid');o.append(d)
        dump('scan',o);pic('scan',o[::4])
    if 'bust' in A:
        o=[]
        for i in range(4):
            a=2*math.pi*i/4;o.append(spr(HIM,dict(ST,rroot=(0,-10,0),neck=(8-1.0*math.cos(a),-8+1.4*math.sin(a),0)),beard=False,SM=.25,open=.7,aon=12,yaw=0,pitch=2,w=300,h=520,ext=.86,cen=(0,.60,0)))
        for q in o:q.pop('pid')
        dump('bust',o);pic('bust',o[:1])
