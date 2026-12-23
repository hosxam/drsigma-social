"""the pink bathroom at night, the man (older, grey hair, striped pyjamas) always seen from behind, always dressed; toilet bowl from above; the sink; the dark hall"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from world import *
import world as WO,math,time
HERE='/home/claude/px/vid/strawgland/';t0=time.time();FL=0.;ZW=-.55
def SET(n,m):O._C[n]=[(n,m)]
SKX=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8)
PJ=hx('0c1430 16224a 223468 324c88 4668a6 6286be 82a4d2 a6c2e2 c8dcee e4eff8 ffffff')
PINK=hx('2c0a18 4c1428 70243a 94384c b45060 cc6c74 de8a8a eaa8a0 f4c6ba fbe2d6 fff6ee');PLASTER=hx('120a1e 1e1230 2c1c44 3c2a5a 503a70 664e86 7e669a 9882ae b4a2c4 d2c6da f0eaf4')
CER=hx('4a3a4e 6a5868 8a7886 aa9aa4 c4b8be d8d0d2 e8e2e0 f4f0ec fcfaf6 ffffff ffffff');BRS=P2['brass']
def ell(rx,rz,y,cx,cz,n=56,p=1.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return np.stack([cx+rx*np.sin(a),np.full(n,y),cz+rz*np.cos(a)*np.where(np.cos(a)>0,1.12,.90)],1)
TX,TZ=0.,-.17                                              # toilet bowl centre
def fn(m):m.fix_normals();return m
SET('t_bowl',loft([ell(.11,.16,0,TX,TZ-.04),ell(.10,.15,.10,TX,TZ-.04),ell(.12,.17,.22,TX,TZ-.02),ell(.175,.215,.36,TX,TZ),ell(.185,.225,.395,TX,TZ),ell(.185,.225,.41,TX,TZ),ell(.135,.170,.41,TX,TZ),ell(.130,.165,.39,TX,TZ),ell(.115,.145,.30,TX,TZ),ell(.080,.100,.22,TX,TZ-.01),ell(.030,.040,.17,TX,TZ-.02),ell(.001,.001,.165,TX,TZ-.02)]))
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
ROOM=[('b_floor','.',hx('0e0a16 1a1424 2a2234 3c3246 524658 6a5c6c 847682 a0949c bcb2b6 d8d0d0 f2ecea'),'x'),('b_tile','.',PINK,'x'),('b_wall','.',PLASTER,'x'),('b_rail','.',hx('1c0410 340a1c 50142a 6e2038 8c3048 a8485c c06674 d4868e e4a8a8 f2ccc6 fdeae4'),'x'),('b_win','.',BRS,'cartilage'),('b_sky','.',PLASTER,'x'),('b_bar','.',BRS,'x'),('b_ck','.',BRS,'cartilage'),('b_cf','.',CER,'x'),('b_roll','.',CER,'x'),('b_pap','.',CER,'x'),('b_hold','.',BRS,'cartilage'),('b_mat','.',P2['teal'],'bone'),('l_arm','.',BRS,'cartilage'),('l_sh','.',hx('7a3c0c a8601a d08a30 eab24c f8d478 ffecac fff8d8 ffffff'),'x'),('t_bowl','.',CER,'cartilage'),('t_seat','.',hx('2a0a10 4a141c 6e2028 903238 ae484a c86464 dc8480 eaa6a0 f6c8c0 fde4de ffffff'),'cartilage'),('t_water','.',P_l_['w'] if 0 else hx('0a2a3a 14485c 226a80 3a8ea2 64b2c0 98d2d8 c8ecee ffffff'),'x'),('t_tank','.',CER,'cartilage'),('t_lid','.',hx('2a0a10 4a141c 6e2028 903238 ae484a c86464 dc8480 eaa6a0 f6c8c0 fde4de ffffff'),'cartilage'),('t_btn','.',BRS,'cartilage')]
def hem(yend=-.115,off=.030):
    v=SKN.vertices;v=v[~((np.abs(v[:,0])>armb(v[:,1])-.01)&(v[:,1]>-.12))];th=np.linspace(0,2*np.pi,64,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p;ys=np.linspace(.36,yend,40);W_=[];Z=[]
    for y in ys:k=np.abs(v[:,1]-max(y,-.02))<.012;W_.append(np.abs(v[k,0]).max());Z.append((v[k,2].min(),v[k,2].max()))
    W_=np.array(W_);Z=np.array(Z);W_=np.maximum(np.maximum.accumulate(W_),W_.max()*(.90+.10*ss_(ys,.36,.05)));Z[:,0]=np.minimum(np.minimum.accumulate(Z[:,0]),Z[:,0].min()*(.93+.07*ss_(ys,.36,.0)));W_=gaussian_filter(W_,3);Z=np.stack([gaussian_filter(Z[:,i],3) for i in(0,1)],1);R=[]
    for y,w,(z0,z1) in zip(ys,W_,Z):f=off*.75*ss_(y,.38,.22)+.002+.005*np.sin(th*9+1)*ss_(y,.10,yend);R.append(np.stack([(w+f)*sg(np.sin(th),.92),np.full(64,y),(z0+z1)/2+((z1-z0)/2+f)*sg(np.cos(th),.85)],1))
    return loft(R)
SET('h_hem',hem())
def himL():return [('h_under','.',PJ,'bone'),('h_skinc','.',SKX,'skin'),('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x'),('h_trou','.',PJ,'bone'),('h_boot','.',P2['walnut'],'bone'),('h_shirt','.',PJ,'bone'),('h_coll','.',PJ,'x'),('h_hem','.',PJ,'bone')]
_ps=WO.poser;_rest={}
CB=dict(yaw=-20,pitch=9,ext=520/205.,cen=(-.02,1.13,-.1),w=300,h=520)
def stripes(d,P):
    """pyjama stripes follow the cloth: rest coordinates from an un-posed copy"""
    nm=np.array(d['names']+['']);N_=nm[d['pid']];R=d['rest'];x,y,z=R[...,0],R[...,1],R[...,2];im=d['im'];arm=isarm(R.reshape(-1,3)).reshape(x.shape);k=np.isin(N_,['h_shirt','h_under','h_trou','h_coll','h_hem']);a=np.arctan2(x-np.where(arm,np.sign(x)*.27,np.where(N_=='h_trou',np.sign(x)*.12,0)),z+.02)*np.where(arm,.075,np.where(N_=='h_trou',.09,.15));s=((a/.030)%1);q=k&(s<.24);im[q]=np.clip(im[q]*np.array([1.25,.62,.62])+np.array([50,0,10]),0,255).astype(np.uint8);q=k&(s>.42)&(s<.50);im[q]=np.minimum(255,im[q]*1.18+18).astype(np.uint8)
def decor(d,lamp=1.):
    nm=np.array(d['names']+['']);N_=nm[d['pid']];X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'].astype(float);bb=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
    k=N_=='b_tile';a=x/.16;b=y/.16;ia,ib=np.floor(a),np.floor(b);e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));t=vn(np.stack([ia,ib,0*ia],-1),1.7,3);im[k]*=(1+.16*t[k])[:,None];q=k&(e<.045);im[q]*=.50;q=k&((a-ia)>.05)&((a-ia)<.12)&(e>.045)|k&((b-ib)>.88)&((b-ib)<.955);im[q]=np.minimum(255,im[q]*1.22+10);q=k&(ib==6)&(e>.045);r=np.abs(a-ia-.5)+np.abs(b-ib-.5);im[q&(r<.34)]*=np.array([.35,.62,.78]);im[q&(r<.13)]=np.array([240,190,90])
    k=N_=='b_floor';ch=(np.floor(x/.21)+np.floor((z+.05)/.21))%2;im[k&(ch>0)]=np.minimum(255,im[k&(ch>0)]*1.9+34);e=np.minimum(np.abs(x/.21-np.round(x/.21)),np.abs((z+.05)/.21-np.round((z+.05)/.21)));im[k&(e<.03)]*=.55
    k=N_=='b_wall';im[k]*=(1+.05*vn(X*np.array([1,1,0]),34,5)[k])[:,None]
    k=N_=='b_sky';im[k]=np.array([22,28,74]);q=k&(np.hypot(x-WX+.05,y-WY-.05)<.085);im[q]=(250,238,200);q=k&(np.hypot(x-WX+.01,y-WY-.075)<.075);im[q]=np.array([26,34,84]);st=vn(X*np.array([1,1,0]),170,8);im[k&(st>.80)]=(220,226,255)
    k=N_=='b_cf';im[k]=(im[k]*.9+22).clip(0,255);r=np.hypot(x-KX,y-KY);th=np.arctan2(x-KX,y-KY);tk=np.abs(((th/(2*np.pi)*12+.5)%1)-.5)*2*np.pi/12*r;im[k&(tk<.006)&(r>.095)&(r<.120)]=(50,30,50)
    k=N_=='t_water';im[k]=im[k]*.75
    # light: warm lamp on the left, cool moon from the window
    L=np.array([LAMP[0],LAMP[1],ZW+.2]);dd=np.linalg.norm(X-L,axis=-1);f=lamp*np.clip(1.35/(1+(dd/.85)**2),0,1.1)[...,None];F=im*(np.array([.60,.56,.80])+f*np.array([.92,.66,.26]));k=np.char.startswith(N_.astype(str),'h_');F[k]=(im*(np.array([.72,.72,.92])+f*np.array([.62,.46,.20])))[k]
    gl=np.exp(-(((x-L[0])/.42)**2+((y-L[1]-.05)/.42)**2))*(z<ZW+.1);F+=(gl*lamp*(bb+.8))[...,None]*np.array([90,58,14]);k=N_=='l_sh';F[k]=(im*np.array([1.2,1.08,.85])+20)[k] if lamp>.3 else im[k]*.5;k=N_=='b_sky';F[k]=im[k];d['im']=np.clip(F,0,255).astype(np.uint8);return d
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
TH=(-1,.15,0)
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
if __name__=='__main__':
    A=sys.argv[1:]
    if 'test' in A:
        B=base(1);K=reach(B,HANDW,X0S);d=rs(dict(B,**K),ROOM+himL(),CB,10);cv2.imwrite(HERE+'w/bath.png',cv2.resize(d['im'][...,::-1],None,fx=2,fy=2,interpolation=0));print(time.time()-t0)

    sv=lambda n,o:(pickle.dump(o,open(HERE+f'a/{n}.pkl','wb')),print(n,round(time.time()-t0),flush=True))
    mixP=lambda a,b,k:{q:tuple(lp_(np.array(a[q],float),np.array(b[q],float),k)) if np.ndim(a[q]) else lp_(a[q],b[q],k) for q in a if q in b}
    if 'man' in A:
        B=base(1);K=reach(B,HANDW,X0S);T1=dict(B,**K);R0=dict(base(0),shR=(6,0,10),elR=(-16,0,0),twR=85);o={}
        pts=None;o['slap']=[]
        for k in(.0,.25,.5,.75,.92,1.):
            P=mixP(R0,T1,k);
            if 0<k<.9:P['elR']=(P['elR'][0]-55*math.sin(math.pi*k),P['elR'][1],P['elR'][2])
            d=rs(P,ROOM+himL(),CB,12);o['slap'].append(d['im'])
        o['pix']={n:[float(np.ravel(a)[0]) for a in d['pix'](np.array(q))] for n,q in dict(ck=(KX,KY,ZW+.05),ckx=(KX+.1,KY,ZW+.05),cky=(KX,KY+.1,ZW+.05),hand=tuple(HANDW),bowl=(TX,.42,TZ)).items()}
        o['tense']=[]
        for i in range(6):
            q=math.sin(2*math.pi*i/6);P=dict(T1);b=base(1.+.10*q,q);P['neck']=b['neck'];P['waist']=(T1['waist'][0]+.8*q,0,.6*q);P['shL']=b['shL'];o['tense'].append(rs(P,ROOM+himL(),CB,12)['im'])
        o['relax']=[]
        for i in range(4):b=base(0,1.2*math.sin(math.pi*i/3));b.update(shR=(6,0,10+1.2*math.sin(math.pi*i/3)),elR=(-16,0,0),twR=85);o['relax'].append(rs(b,ROOM+himL(),CB,12)['im'])
        sv('man',o);cv2.imwrite(HERE+'w/man.png',np.concatenate(o['slap'][::2]+o['tense'][::3]+o['relax'][:1],1)[...,::-1])
    if 'bowl' in A:
        c=dict(yaw=-16,pitch=60,ext=.74,cen=(TX,.34,TZ+.03),w=300,h=520);d=rs(None,ROOM,c,20);wm=d['pid']==d['names'].index('t_water');cv2.imwrite(HERE+'w/bowl.png',d['im'][...,::-1]);sv('bowl',dict(im=d['im'],wm=wm,X=(d['P'][...,0]-TX),Z=(d['P'][...,2]-TZ)))
    if 'sink' in A:
        SY=.86;SZ=ZW+.25;E=lambda rx,rz,y:np.stack([rx*np.sin(np.linspace(0,2*np.pi,60,endpoint=False)),np.full(60,y),SZ+rz*np.cos(np.linspace(0,2*np.pi,60,endpoint=False))],1)
        SET('s_bas',loft([E(.03,.03,SY-.24),E(.10,.09,SY-.22),E(.21,.17,SY-.14),E(.275,.215,SY-.03),E(.285,.225,SY),E(.275,.215,SY+.012),E(.235,.178,SY+.006),E(.225,.168,SY-.02),E(.19,.14,SY-.09),E(.10,.075,SY-.125),E(.001,.001,SY-.13)]));SET('s_ped',loft([E(.12,.10,0),E(.10,.08,.06),E(.065,.06,.3),E(.075,.07,.6),E(.11,.09,SY-.17)]))
        SET('s_tap',cat(cyl((0,SY+.0,SZ-.19),(0,SY+.17,SZ-.19),.017),*[cyl((0,SY+.17+.035*math.sin(a),SZ-.19+.055-.055*math.cos(a)),(0,SY+.17+.035*math.sin(a+.4),SZ-.19+.055-.055*math.cos(a+.4)),.015) for a in np.arange(0,2.8,.35)],cyl((0,SY+.175,SZ-.082),(0,SY+.14,SZ-.080),.015),*[cyl((sx*.07,SY,SZ-.19),(sx*.07,SY+.05,SZ-.19),.012) for sx in(-1,1)],*[cyl((sx*.07-.03,SY+.055,SZ-.19),(sx*.07+.03,SY+.055,SZ-.19),.009) for sx in(-1,1)],*[cyl((sx*.07,SY+.055,SZ-.22),(sx*.07,SY+.055,SZ-.16),.009) for sx in(-1,1)]));SET('s_plug',cyl((0,SY-.128,SZ),(0,SY-.112,SZ),.022))
        SET('b_mir',rbox(-.24,.24,1.36,2.02,ZW,ZW+.02,.01,3));SET('b_glass',BX(-.21,.21,1.39,1.99,ZW+.02,ZW+.024))
        RM=[l for l in ROOM if l[0] in('b_floor','b_tile','b_wall','b_rail')]+[('s_bas','.',CER,'cartilage'),('s_ped','.',CER,'cartilage'),('s_tap','.',BRS,'cartilage'),('s_plug','.',P2['dark'],'cartilage'),('b_mir','.',BRS,'cartilage'),('b_glass','.',hx('1c2444 2c3a66 445a88 6480a8 8cA8c4 b8cede e0ecf2 ffffff'),'x')];c=dict(yaw=-14,pitch=30,ext=1.02,cen=(0,.86,SZ),w=300,h=520);o=[]
        for i in range(9):
            y=SY-.115+(.121)*i/8;q=np.interp(y,[SY-.13,SY-.125,SY-.09,SY-.02,SY+.006],[.01,.10,.19,.225,.236]);SET('s_wat',trimesh.creation.cylinder(radius=1,height=.0015,sections=60,transform=np.array([[q,0,0,0],[0,0,1,y],[0,q*.755,0,SZ],[0,0,0,1.]])));d=rs(None,RM+[('s_wat','.',hx('0a3050 125078 1e78a8 3aa2cc 70c8e2 b0e6f2 e8fafc ffffff'),'x')],c,10);o.append(dict(im=d['im'],wm=d['pid']==d['names'].index('s_wat')));f=d['pix']
        g=lambda q:[float(np.ravel(a)[0]) for a in f(np.array(q))];pt=dict(tap=g((0,SY+.14,SZ-.080)),drain=g((0,SY,SZ-.08)),rim=[g((.285*math.sin(a),SY+.004,SZ+.225*math.cos(a))) for a in np.linspace(-1.35,1.35,40)],low=[g((.12*math.sin(a),SY-.215,SZ+.10*math.cos(a))) for a in np.linspace(-1.35,1.35,40)],floor=g((0,0,SZ+.2)))
        sv('sink',dict(fr=o,pt=pt));cv2.imwrite(HERE+'w/sink.png',np.concatenate([o[0]['im'],o[4]['im'],o[8]['im']],1)[...,::-1])
    if 'hall' in A:
        c=dict(yaw=-12,pitch=9,ext=520/185.,cen=(.25,1.15,-.2),w=300,h=520);DX=.62
        SET('h2_wall',cat(BX(-4,DX,0,4,ZW-.05,ZW),BX(DX+.74,4,0,4,ZW-.05,ZW),BX(DX,DX+.74,2.05,4,ZW-.05,ZW)));SET('h2_in',BX(DX-.3,DX+1.2,0,2.3,ZW-.9,ZW-.85));SET('h2_fr',cat(BX(DX-.06,DX,0,2.11,ZW-.05,ZW+.02),BX(DX+.74,DX+.80,0,2.11,ZW-.05,ZW+.02),BX(DX-.06,DX+.80,2.05,2.11,ZW-.05,ZW+.02)));SET('h2_bed',cat(rbox(-1.7,-.42,.18,.46,ZW+.03,ZW+.80,.05,4),rbox(-.42,-.36,.0,.62,ZW+.02,ZW+.82,.02,3)));SET('h2_bl',grid(lambda u,v:(lp_(-1.7,-.44,u),.47+.05*np.sin(u*13+v*5)*np.sin(v*6+u*3)+.05*np.sin(u*5)**2,lp_(ZW+.03,ZW+.84,v)),70,40));SET('h2_tl',BX(DX,DX+.74,0,1.2,ZW-.86,ZW-.84))
        FLR=('b_floor','.',P2['plank'],'x');SET('h2_floor',BX(-4,4,-.05,0,-1.6,4));SET('h2_sk',cat(BX(-4,DX-.06,0,.12,ZW,ZW+.015),BX(DX+.80,4,0,.12,ZW,ZW+.015)))
        L=[('h2_floor','.',P2['plank'],'x'),('h2_wall','.',hx('0a0a20 101432 1a2046 262e5c 344074 46568e 5c70a8 7c90c0 a4b4d6 ccd6ea f0f4fa'),'x'),('h2_in','.',PINK,'x'),('h2_tl','.',PINK,'x'),('h2_fr','.',P2['cream'],'x'),('h2_bed','.',P2['walnut'],'bone'),('h2_bl','.',P2['must'],'bone'),('h2_sk','.',P2['cream'],'x')];d=sprite(L,aol=.2,aon=14,**c);nm=np.array(d['names']+['']);N_=nm[d['pid']];X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'].astype(float);k=N_=='h2_floor';im[k&((z/.14)%1<.06)]*=.55;k=np.isin(N_,['h2_tl','h2_in']);a,b=x/.16,y/.16;e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));im[k&(e<.05)]*=.6
        bb=np.tile(B8,(66,38))[:520,:300];cone=(z>ZW)&(x>DX-.02-(z-ZW)*.55)&(x<DX+.76+(z-ZW)*.15);f=np.where(cone&(y<.3),1.0*np.clip(1.4-(z-ZW),0,1),0)[...,None];F=im*(np.array([.42,.44,.72])+f*np.array([1.2,.9,.45]));k=np.isin(N_,['h2_tl','h2_in']);F[k]=(im*np.array([1.45,1.2,1.0])+26)[k];k=N_=='h2_fr';F[k]=(im*np.array([1.0,.85,.7]))[k];g=np.exp(-((np.maximum(np.abs(x-DX-.37)-.4,0)/.18)**2))*(N_=='h2_wall')*(y<2.4);F+=(g*(bb+.7))[...,None]*np.array([60,36,14]);bg=np.clip(F,0,255).astype(np.uint8)
        o=[]
        for i in range(8):
            q=i/8;s=math.sin(2*math.pi*q);cc=math.cos(2*math.pi*q);hy=.905-.016*abs(s);P=dict(rroot=(0,100,0),root=(.25,hy,.15),waist=(10,3*s,0),neck=(8,0,0));WO.legs(P,hy,(.19*s,.085+.06*max(0,cc)),(-.19*s,.085+.06*max(0,-cc)),0,0);P.update(shL=(4+18*s,0,-7),shR=(4-18*s,0,7),elL=(-22,0,0),elR=(-22,0,0),twL=85,twR=85);f=_ps(P);d=sprite(himL(),deform=lambda v,n:f(v,n),aol=.12,aon=10,**c);from scipy.spatial import cKDTree
            d['rest']=np.zeros(d['P'].shape)
            for j,n in enumerate(d['names']):
                if n in('h_shirt','h_under','h_trou','h_coll','h_hem'):
                    k=d['pid']==j
                    if k.any():v=np.asarray(O._C[n][0][1].vertices);_,u=cKDTree(f(v,n)).query(d['P'][k]);d['rest'][k]=v[u]
            paint(d,P,beard=True);stripes(d,P);im=np.clip(d['im']*np.array([.80,.72,.92]),0,255).astype(np.uint8);o.append((im,d['m']))
        sv('hall',dict(bg=bg,man=o));a=bg.copy();a[o[1][1]]=o[1][0][o[1][1]];cv2.imwrite(HERE+'w/hall.png',a[...,::-1])
