"""the pink bathroom at night, the man (older, grey hair, striped pyjamas) always seen from behind, always dressed; toilet bowl from above; the sink; the dark hall"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from world import *
import world as WO,math,time
HERE='/home/claude/px/vid/thinpouch/';t0=time.time();FL=0.;ZW=-.55
def SET(n,m):O._C[n]=[(n,m)]
SKX=hx('160a08 2a140e 442216 603422 7c482e 965e3e b07650 c8906a dcae8a eecbae fbe8d6')
SH=hx('04160e 08261a 0e3a28 165038 206a4a 2e845e 469e76 6ab894 98d0b4 c8e8d6 f2fcf6');TR_=hx('10141e 1a2030 262e42 343e56 44506c 566482 6c7c9a 8898b2 a8b6ca ccd6e2 f0f4f8')
PJ_=hx('0c1430 16224a 223468 324c88 4668a6 6286be 82a4d2 a6c2e2 c8dcee e4eff8 ffffff')
PINK=hx('3c5264 5e7888 829ca8 a2b8c0 bccdd2 d0dee0 e0eaea ecf4f2 f6fbf9 fdfffe ffffff');PLASTER=hx('1a3a44 28545e 3a707a 508c94 6aa6ac 86bebe a2d2ce bce2dc d4f0e8 e8f9f3 fbfffd')
CER=hx('2c3c4a 4a5e6c 6c828e 8ea4ae aec2c8 c8d8dc deebec eff8f8 fbffff ffffff ffffff');BRS=P2['brass']
def ell(rx,rz,y,cx,cz,n=56,p=1.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return np.stack([cx+rx*np.sin(a),np.full(n,y),cz+rz*np.cos(a)*np.where(np.cos(a)>0,1.12,.90)],1)
TX,TZ=0.,-.17                                              # toilet bowl centre
def fn(m):m.fix_normals();return m
SET('t_bowl',loft([ell(.11,.16,0,TX,TZ-.04),ell(.10,.15,.10,TX,TZ-.04),ell(.14,.19,.22,TX,TZ-.01),ell(.175,.215,.36,TX,TZ),ell(.185,.225,.395,TX,TZ),ell(.185,.225,.41,TX,TZ),ell(.135,.170,.41,TX,TZ),ell(.130,.165,.39,TX,TZ),ell(.115,.145,.30,TX,TZ),ell(.080,.100,.22,TX,TZ-.01),ell(.030,.040,.17,TX,TZ-.02),ell(.001,.001,.165,TX,TZ-.02)]))
SET('t_seat',loft([ell(.192,.232,.412,TX,TZ),ell(.196,.236,.425,TX,TZ),ell(.186,.226,.436,TX,TZ),ell(.140,.176,.436,TX,TZ),ell(.130,.166,.425,TX,TZ),ell(.132,.168,.412,TX,TZ)]))
SET('t_water',trimesh.creation.cylinder(radius=1,height=.002,sections=48,transform=np.array([[.098,0,0,TX],[0,0,1,.262],[0,.122,0,TZ-.0],[0,0,0,1.]])))
SET('t_tank',cat(rbox(TX-.20,TX+.20,.44,.80,ZW+.01,ZW+.155,.03,4),rbox(TX-.21,TX+.21,.80,.835,ZW+.005,ZW+.165,.014,3)))
def _lid():
    m=loft([ell(.19,.23,0,0,0),ell(.195,.235,.010,0,0),ell(.18,.22,.022,0,0),ell(.001,.001,.024,0,0)]);v=m.vertices@rot(97,0,0).T;return trimesh.Trimesh(v+np.array([TX,.64,ZW+.195]),m.faces,process=False)
SET('t_lid',_lid());SET('t_btn',cyl((TX,.835,ZW+.10),(TX,.848,ZW+.10),.028))
SET('b_floor',BX(-4,4,-.05,0,ZW,4));SET('b_tile',BX(-4,4,0,1.28,ZW-.05,ZW));SET('b_wall',BX(-4,4,1.28,4,ZW-.05,ZW-.01));SET('b_rail',cat(BX(-4,4,1.28,1.325,ZW-.05,ZW+.018),BX(-4,4,0,.09,ZW-.05,ZW+.012)))
WX,WY,WR=.56,1.86,.23
SET('b_win',fn(trimesh.Trimesh(*(lambda m:(m.vertices+[WX,WY,ZW],m.faces))(trimesh.creation.torus(WR,.026,major_sections=60,minor_sections=10)),process=False)));SET('b_sky',cyl((WX,WY,ZW-.03),(WX,WY,ZW+.004),WR))
SET('b_bar',cat(BX(WX-.010,WX+.010,WY-WR,WY+WR,ZW,ZW+.012),BX(WX-WR,WX+WR,WY-.010,WY+.010,ZW,ZW+.012)))
KX,KY=-.47,1.93
SET('b_ck',cyl((KX,KY,ZW),(KX,KY,ZW+.045),.155));SET('b_cf',cyl((KX,KY,ZW+.02),(KX,KY,ZW+.050),.130))
SET('b_roll',cat(cyl((.40,.78,ZW+.06),(.54,.78,ZW+.06),.055)));SET('b_pap',BX(.405,.535,.60,.78,ZW+.112,ZW+.116));SET('b_hold',cat(cyl((.375,.78,ZW+.06),(.565,.78,ZW+.06),.012),cyl((.375,.78,ZW),(.375,.78,ZW+.06),.012),cyl((.565,.78,ZW),(.565,.78,ZW+.06),.012)))
SET('b_mat',grid(lambda u,v:(lp_(-.42,.42,u),.012+.004*np.sin(u*90)*np.sin(v*70),lp_(.02,.55,v)),60,40))
LAMP=(-.86,1.72)
SET('l_arm',cat(cyl((LAMP[0],LAMP[1]-.12,ZW),(LAMP[0],LAMP[1]-.12,ZW+.13),.014),cyl((LAMP[0],LAMP[1]-.12,ZW+.13),(LAMP[0],LAMP[1]-.03,ZW+.13),.012)));SET('l_sh',lathe([(.055,-.05),(.115,.0),(.125,.06),(.10,.12),(.05,.155),(.001,.16)],(LAMP[0],LAMP[1],ZW+.13)))
ROOM=[('b_floor','.',hx('0c121c 162030 223046 32445c 465a74 5e748c 7a90a4 9aaebc bccad2 dce6ea fafdfd'),'x'),('b_tile','.',PINK,'x'),('b_wall','.',PLASTER,'x'),('b_rail','.',hx('060c20 0c1632 142248 1e3262 2c467e 40609a 5a7eb4 7c9eca a4c0de cce0f0 f0f8ff'),'x'),('b_win','.',BRS,'cartilage'),('b_sky','.',PLASTER,'x'),('b_bar','.',BRS,'x'),('b_ck','.',BRS,'cartilage'),('b_cf','.',CER,'x'),('b_roll','.',CER,'x'),('b_pap','.',CER,'x'),('b_hold','.',BRS,'cartilage'),('b_mat','.',hx('3a1014 5c1c1e 842c2a a8423a c65c4c dc7a64 ec9a80 f6ba9e fcd8c0 fff0e2 ffffff'),'bone'),('l_arm','.',BRS,'cartilage'),('l_sh','.',hx('7a3c0c a8601a d08a30 eab24c f8d478 ffecac fff8d8 ffffff'),'x'),('t_bowl','.',CER,'cartilage'),('t_seat','.',hx('24303c 3c4c5a 5a6c7a 7c909c 9cb0ba bccdd4 d6e4e8 eaf4f6 f8fdfd ffffff ffffff'),'cartilage'),('t_water','.',P_l_['w'] if 0 else hx('0a2a3a 14485c 226a80 3a8ea2 64b2c0 98d2d8 c8ecee ffffff'),'x'),('t_tank','.',CER,'cartilage'),('t_lid','.',hx('24303c 3c4c5a 5a6c7a 7c909c 9cb0ba bccdd4 d6e4e8 eaf4f6 f8fdfd ffffff ffffff'),'cartilage'),('t_btn','.',BRS,'cartilage')]
def hem(yend=-.115,off=.030):
    v=SKN.vertices;v=v[~((np.abs(v[:,0])>armb(v[:,1])-.01)&(v[:,1]>-.12))];th=np.linspace(0,2*np.pi,64,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p;ys=np.linspace(.36,yend,40);W_=[];Z=[]
    for y in ys:k=np.abs(v[:,1]-max(y,-.02))<.012;W_.append(np.abs(v[k,0]).max());Z.append((v[k,2].min(),v[k,2].max()))
    W_=np.array(W_);Z=np.array(Z);W_=np.maximum(np.maximum.accumulate(W_),W_.max()*(.90+.10*ss_(ys,.36,.05)));Z[:,0]=np.minimum(np.minimum.accumulate(Z[:,0]),Z[:,0].min()*(.93+.07*ss_(ys,.36,.0)));W_=gaussian_filter(W_,3);Z=np.stack([gaussian_filter(Z[:,i],3) for i in(0,1)],1);R=[]
    for y,w,(z0,z1) in zip(ys,W_,Z):f=off*.75*ss_(y,.38,.22)+.002+.005*np.sin(th*9+1)*ss_(y,.10,yend);R.append(np.stack([(w+f)*sg(np.sin(th),.92),np.full(64,y),(z0+z1)/2+((z1-z0)/2+f)*sg(np.cos(th),.85)],1))
    return loft(R)
SET('h_hem',hem())
def himL():return [('h_under','.',SH,'bone'),('h_skinc','.',SKX,'skin'),('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x'),('h_trou','.',TR_,'bone'),('h_boot','.',P2['dark'],'bone'),('h_shirt','.',SH,'bone'),('h_coll','.',SH,'x'),('h_hem','.',SH,'bone')]
_ps=WO.poser;_rest={}
CB=dict(yaw=-20,pitch=9,ext=520/205.,cen=(-.02,1.13,-.1),w=300,h=520)
def stripes(d,P):
    """pyjama stripes follow the cloth: rest coordinates from an un-posed copy"""
    nm=np.array(d['names']+['']);N_=nm[d['pid']];R=d['rest'];x,y,z=R[...,0],R[...,1],R[...,2];im=d['im'];arm=isarm(R.reshape(-1,3)).reshape(x.shape);k=np.isin(N_,['h_shirt','h_under','h_trou','h_coll','h_hem']);a=np.arctan2(x-np.where(arm,np.sign(x)*.27,np.where(N_=='h_trou',np.sign(x)*.12,0)),z+.02)*np.where(arm,.075,np.where(N_=='h_trou',.09,.15));s=((a/.030)%1);q=k&(s<.24);im[q]=np.clip(im[q]*np.array([1.25,.62,.62])+np.array([50,0,10]),0,255).astype(np.uint8);q=k&(s>.42)&(s<.50);im[q]=np.minimum(255,im[q]*1.18+18).astype(np.uint8)
def decor(d,lamp=1.):
    nm=np.array(d['names']+['']);N_=nm[d['pid']];X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'].astype(float);bb=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
    k=N_=='b_tile';a=x/.16;b=y/.16;ia,ib=np.floor(a),np.floor(b);e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));t=vn(np.stack([ia,ib,0*ia],-1),1.7,3);im[k]*=(1+.16*t[k])[:,None];q=k&(e<.045);im[q]*=.50;q=k&((a-ia)>.05)&((a-ia)<.12)&(e>.045)|k&((b-ib)>.88)&((b-ib)<.955);im[q]=np.minimum(255,im[q]*1.22+10);q=k&(ib==6)&(e>.045);r=np.abs(a-ia-.5)+np.abs(b-ib-.5);im[q]*=np.array([.20,.36,.62]);im[q&(r<.20)]=np.array([246,120,92])
    k=N_=='b_floor';ch=(np.floor(x/.21)+np.floor((z+.05)/.21))%2;im[k&(ch>0)]=np.minimum(255,im[k&(ch>0)]*1.9+34);e=np.minimum(np.abs(x/.21-np.round(x/.21)),np.abs((z+.05)/.21-np.round((z+.05)/.21)));im[k&(e<.03)]*=.55
    k=N_=='b_wall';im[k]*=(1+.05*vn(X*np.array([1,1,0]),34,5)[k])[:,None]
    k=N_=='b_cf';im[k]=(im[k]*.9+22).clip(0,255);r=np.hypot(x-KX,y-KY);th=np.arctan2(x-KX,y-KY);tk=np.abs(((th/(2*np.pi)*12+.5)%1)-.5)*2*np.pi/12*r;im[k&(tk<.006)&(r>.095)&(r<.120)]=(50,30,50)
    
    # daylight from a window high on the left
    lx=np.clip(1.06-.16*(x+.5)-.05*np.abs(y-1.5),.70,1.16)[...,None];F=im*lx*np.array([1.0,1.0,1.02]);sun=((N_=='b_wall')|(N_=='b_tile'))&(np.abs((x-.62*y+.92)%9-0)<.0);k=N_=='b_sky';F[k]=np.array([196,236,250])+0*im[k];q=k&(y>WY+.03);F[q]=(226,248,255);k=np.char.startswith(N_.astype(str),'h_');F[k]=(im*np.array([1.03,1.02,1.0]))[k];d['im']=np.clip(F,0,255).astype(np.uint8);return d
def rs(P,L,cm,aon=14,lamp=1.,only=False):
    f=_ps(P) if P else None
    if P:
        d=sprite(L,deform=lambda v,n:f(v,n) if n[:2]=='h_' else v,aol=.12,aon=aon,**cm)
        # rest coordinates per pixel: nearest vertex of the posed cloth
        from scipy.spatial import cKDTree
        d['rest']=np.zeros(d['P'].shape)
        for i,n in enumerate(d['names']):
            if n in('h_shirt','h_under','h_trou','h_coll','h_hem'):
                k=d['pid']==i
                if k.any():v=np.asarray(O._C[n][0][1].vertices);_,j=cKDTree(f(v,n)).query(d['P'][k],k=3);d['rest'][k]=v[j].mean(1)
        paint(d,P,beard=False);stripes(d,P)
    else:d=sprite(L,aol=.12,aon=aon,**cm)
    decor(d,lamp);return d
_IK={}
TH=(0,1,-.1)
def reach(B,tg,x0s,dirw=(0,1,-.15)):
    """right arm so that the palm sits at tg on the wall"""
    from scipy.optimize import minimize
    v=SKN.vertices;k=(v[:,0]<-.40)&isarm(v);h=v[k];tip=h[np.argsort(h[:,1])[:60]].mean(0);palm=h[(h[:,1]>tip[1]+.07)&(h[:,1]<tip[1]+.12)].mean(0);wr=h[(h[:,1]>tip[1]+.17)&(h[:,1]<tip[1]+.20)].mean(0);lv=np.abs(h[:,1]-tip[1]-.10)<.02;th_=h[lv][h[lv][:,2].argmax()];li=h[lv][h[lv][:,2].argmin()];Q=np.array([palm,wr,tip,th_,li]);dw=np.array(dirw,float);dw/=np.linalg.norm(dw)
    def f(x):
        q=_ps(dict(B,shR=tuple(x[:3]),elR=(x[3],x[4],0),twR=x[5]))(Q,'h_skinc');d=q[2]-q[1];d/=np.linalg.norm(d)+1e-9;e=q[3]-q[4];e/=np.linalg.norm(e)+1e-9;return 400*((q[0]-tg)**2).sum()+.35*((d-dw)**2).sum()+.35*((e-np.array(TH))**2).sum()+3e-5*(x[1]**2+x[2]**2+x[4]**2)+1e-3*max(0,x[3])**2+2e-5*(x[5]-85)**2
    b=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=2500,xatol=.05,fatol=1e-5)) for x0 in x0s),key=lambda r:r.fun);x=b.x;print('ik',round(b.fun,3),x.round(1));return dict(shR=tuple(x[:3]),elR=(x[3],x[4],0),twR=x[5])
def base(tense=1.,br=0.):
    P=dict(rroot=(0,180,0),root=(-.02,.905,.215),waist=(20*tense+3,0,0),neck=(10*tense+4+1.5*br,0,0));WO.legs(P,.905,(.06,.085),(-.05,.085),6,6);P.update(shL=(6,0,-10-3*tense-1.2*br),elL=(-16-14*tense,0,0),twL=85);return P
HANDW=np.array([.27,1.46,ZW+.03]);X0S=([-130,0,10,-30,0,85],[-110,20,20,-40,0,-60],[-150,-10,0,-20,0,60],[-90,0,20,-60,0,-90],[-100,-20,30,-50,30,180])

_K=None
def CALM(br):
    global _K
    if _K is None:_K=reach(base(0,0),np.array([.03,1.09,.045]),([-20,-10,20,-90,30,30],[-30,20,10,-90,0,90],[0,-30,30,-80,40,0],[-14,-16,18,-100,60,30]),(-1,.05,0))
    P=base(0,br);P.update(shL=(4,0,-9-1.0*br),elL=(-15,0,0),twL=85);P.update(_K);return P
def knit(d):
    """cream bands round the green jumper"""
    N_=np.array(d['names']+[''])[d['pid']];y=d['P'][...,1];k=np.isin(N_,['h_shirt','h_under','h_hem']);a=((y-1.02)/.105)%1;g=(d['im'].astype(float)@np.array([.3,.59,.11])/255)[...,None];q=k&(a<.30);d['im'][q]=np.clip(np.array([252,240,214])*(.30+1.05*g)+8,0,255).astype(np.uint8)[q];q=k&((np.abs(a-.0)<.03)|(np.abs(a-.30)<.03));d['im'][q]=(d['im'][q]*.72).astype(np.uint8)
def cut_(P,c):
    f=_ps(P);d=sprite(himL(),deform=lambda v,n:f(v,n),aol=.12,aon=12,**c);paint(d,P,beard=False);knit(d);im=np.clip(d['im'].astype(float),0,255).astype(np.uint8);return dict(im=im,m=d['m'])
if __name__=='__main__':
    A=sys.argv[1:];sv=lambda n,o:(pickle.dump(o,open(HERE+f'a/{n}.pkl','wb')),print(n,round(time.time()-t0),flush=True))
    if 'room' in A:
        d=rs(None,ROOM,CB,16);f=d['pix'];g=lambda q:[float(np.ravel(a)[0]) for a in f(np.array(q))];sv('room',dict(im=d['im'],bowl=g((TX,.42,TZ)),floor=g((-.02,.0,.2)),wall=g((-.45,1.95,ZW))))
    if 'man' in A:
        o=[cut_(CALM(math.sin(2*math.pi*i/6)),CB) for i in range(1 if 't' in A else 6)];sv('calm',o)
        r=pickle.load(open(HERE+'a/room.pkl','rb'))['im'].copy();r[o[0]['m']]=o[0]['im'][o[0]['m']];cv2.imwrite(HERE+'w/man.png',r[...,::-1])
    if 'walk' in A:
        o=[];c=dict(CB,yaw=0)
        for i in range(8):
            q=i/8;s=math.sin(2*math.pi*q);cc=math.cos(2*math.pi*q);hy=.905-.016*abs(s);P=dict(rroot=(0,180,0),root=(0,hy,.0),waist=(5,3*s,0),neck=(4,0,0));WO.legs(P,hy,(.19*s,.085+.06*max(0,cc)),(-.19*s,.085+.06*max(0,-cc)),0,0);P.update(shL=(4+18*s,0,-7),shR=(4-18*s,0,7),elL=(-22,0,0),elR=(-22,0,0),twL=85,twR=85);o.append(cut_(P,c))
        sv('walk',o);cv2.imwrite(HERE+'w/walk.png',np.concatenate([a['im'] for a in o[::2]],1)[...,::-1])
    if 'bowl' in A:
        c=dict(yaw=-22,pitch=56,ext=.80,cen=(TX,.36,TZ+.03),w=300,h=520);d=rs(None,[l for l in ROOM if l[0]!='b_mat'],c,20);wm=d['pid']==d['names'].index('t_water');cv2.imwrite(HERE+'w/bowl.png',d['im'][...,::-1]);sv('bowl',dict(im=d['im'],wm=wm,X=(d['P'][...,0]-TX),Z=(d['P'][...,2]-TZ)))
