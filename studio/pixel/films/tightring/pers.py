"""the man (and the second man): loose work shirt worn over the trousers, always covered"""
from rend import *
from body import *
from body import _m
GREY=hx('16161c 26262e 3a3a42 52525a 6a6a72 84848c 9e9ea4 b8b8be d0d0d4 e6e6e8 ffffff')
RUST=hx('240806 420f0a 681b10 8e2a16 b03e1e cc562a e0743e ee9660 f7ba8c fddcc0 fff4e6');RUD=hx('120a12 22101c 361826 4c2230 64303c 7c4048 965658 b0726e c8948a e0bcae f4e2d6');CRM=hx('3a2418 5e4028 86623c ac8852 caa86e dcc08c e8d2a6 f0e0be f8eed6 fffaf0 ffffff')
TEAL=hx('04181c 08282e 0e3e46 165a62 22787e 369698 58b2b0 86ccc6 b4e2da daf4ee ffffff');TED=hx('060e1c 0c1a30 142a48 1e3c60 2c5278 406a90 5a86a8 7ca4c0 a4c4d6 cce0ea f0f8fa')
BRN=hx('120a08 201410 34221a 4a3226 624434 7c5a46 96725a b08e74 c8aa92 e0cab6 f6eadc');SLATE=hx('0a0e18 141a28 202a3c 2e3c54 40516e 566a88 7086a2 90a4ba b2c2d0 d4dee6 f4f8fa');BLK=hx('0a080c 141016 201a22 2e2630 3e3440 524654 685a6a 827284 a08ea0 c4b4c2 ece4ea')
DEN=hx('060a1c 0c1434 14204e 1e3068 2a4284 38569e 4c6eb6 6a8aca 90aadc bccdec e8f0fa');DEN=(DEN*.80).astype(DEN.dtype)
YNG=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee')
def off(v):
    x,y,z=v.T;t=(~isarm(v))*1.;f=np.sin(y*62+2.2*np.sin(x*21)+z*20);g=np.sin(x*60+y*26+z*18);return .013+.0020*f+.0016*g+.024*ss_(y,.26,.02)*t
def shirt():
    sh=lambda c:(isarm(c)&(c[:,1]>.235))|((~isarm(c))&(c[:,1]>-.02)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08)))
    q=shell(sh,off,26);v=q.vertices.copy();x,y,z=v.T;k=(np.abs(x)<armb(y)-.01)&(y<.24);fz=ss_(y,.24,.04);v[:,2]=np.where(k&(z>0),np.maximum(z,.128*fz*np.sqrt(np.clip(1-(x/.19)**2,0,1))),z)
    q.vertices=v;YT=.33;Y0=.075;n=96;th=np.linspace(-np.pi,np.pi,n,endpoint=False);tr=~((np.abs(x)>armb(y)-.012)&(y>-.12))
    def ring(yc):
        k=(np.abs(v[:,1]-yc)<.014)&tr;an=np.arctan2(v[k,0],v[k,2]);rr=np.hypot(v[k,0],v[k,2]);D=np.abs((an[None]-th[:,None]+np.pi)%(2*np.pi)-np.pi)<.10;R=np.array([np.median(rr[d]) if d.any() else np.nan for d in D]);g=np.isnan(R);R[g]=np.interp(th[g],th[~g],R[~g]);return R
    yy_=np.linspace(YT,Y0,18);RR=gaussian_filter(np.array([ring(c) for c in yy_]),(1.4,1.4),mode=('nearest','wrap'));RR=np.maximum.accumulate(RR*1.0,axis=0)*.6+RR*.4;ys=np.concatenate([yy_[:-1],np.linspace(Y0,-.135,56)]);rg=[]
    tv=np.asarray(O._C['h_trou'][0][1].vertices);tv=tv[tv[:,1]>-.15];ta=np.arctan2(tv[:,0],tv[:,2]);tr_=np.hypot(tv[:,0],tv[:,2]);TR=[]
    for yy in ys:
        k=np.abs(tv[:,1]-yy)<.02;D=np.abs((ta[k][None]-th[:,None]+np.pi)%(2*np.pi)-np.pi)<.12;TR.append([tr_[k][d].max() if d.any() else 0 for d in D])
    TR=gaussian_filter(np.array(TR),(1.5,1.2),mode=('nearest','wrap'))
    for i,yy in enumerate(ys):
        R0=RR[min(i,17)];d=ss_(yy,.12,-.135);f=d*(.0042*np.sin(th*9+1.2+yy*9)+.0030*np.sin(th*17+yy*22))+.0014*np.sin(yy*70+3*np.sin(th*2))*ss_(yy,YT,.25);r=R0*(1+.06*d+.08*d*np.abs(np.sin(th))**3)+f+.0015;r=np.where(yy<.13,np.maximum(r,TR[i]+.010+f*.6),r);rg.append(np.stack([r*np.sin(th),np.full(n,yy),r*np.cos(th)],1))
    c=v[q.faces].mean(1);F=q.faces[isarm(c)|(c[:,1]>YT-.02)];return trimesh.util.concatenate([trimesh.Trimesh(v,F,process=False),loft(rg)])
O._C['h_shirt']=[('h_shirt',shirt())]
O._C['h_shoe']=[('h_shoe',shell(lambda c:(c[:,1]<-.80),.013,10))]
G_=lambda n:O._C[n][0][1]
LUMP=np.array([-.078,.018])
def lump(v,name,A,cen=LUMP,r=.040):
    if A<=0 or name!='h_shirt':return v
    x,y,z=v.T;d2=((x-cen[0])/r)**2+((y-cen[1])/(r*.92))**2;k=(z>0)&(~isarm(v));g=np.exp(-np.maximum(d2-.10,0)*1.05);out=v.copy();out[:,2]+=k*g*A*.066;out[:,0]-=k*g*A*.012;an=np.arctan2(y-cen[1],x-cen[0]);out[:,2]+=k*A*.0045*np.sin(an*7+1)*np.exp(-((np.sqrt(d2)-1.75)/.55)**2);return out
MAN=[('h_skinc','skin'),('h_hair','skin'),('h_brow','x'),('h_trou','cloth'),('h_shoe','cloth'),('h_shirt','cloth')]
def fig(P,A=0.,extra=(),noarm=None,drop=(),**kw):
    f=poser(P);pt=[]
    for n,st in MAN:
        if n in drop:continue
        m=G_(n);v0=np.asarray(m.vertices,float);F=m.faces
        if noarm and n in('h_skinc','h_shirt'):
            c=v0[F].mean(1);F=F[~(isarm(c)&(c[:,0]*(1 if noarm=='L' else -1)>0)&(c[:,1]<.50))]
        v=f(lump(v0,n,A),n);pt.append((n,trimesh.Trimesh(v,F,process=False),st,v0))
    return raw(pt+list(extra),**kw)
def rest(d,P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);X=d['X'].astype(float);X=(X-g('root'))@rot(*g('rroot'));j=np.array(J['waist']);W=(X-j)@rot(*g('waist'))+j;j=np.array(J['neck']);return W,(W-j)@rot(*g('neck'))+j
def paint(d,who='A',extra=()):
    """plaid shirt, buttons, beard, small face"""
    A=who=='A';sk,ha,sh,sh2,ln,tr,so=(SK,GREY,RUST,RUD,CRM,DEN,BLK) if A else (YNG,HAIR,TEAL,TED,CRM,SLATE,BLK)
    pal=dict(h_skinc=sk,h_hair=ha,h_brow=ha,h_trou=tr,h_shoe=so,h_shirt=sh);im=col(d,[pal.get(n,None) if n in pal else dict(extra)[n] for n in d['names']])
    nm=np.array(d['names']+['']);pid=nm[d['pid']];h,w=d['m'].shape;b=bb(h,w);X=d['X0'];x,y,z=X[...,0],X[...,1],X[...,2];s=d['view']['s'];S=(pid=='h_shirt')&~d['e'];pl=lambda p:p[np.clip(np.floor(np.clip(d['v'],0,.999)*11+b*.75),0,10).astype(int)]
    arm=isarm(X.reshape(-1,3)).reshape(h,w);ax=np.array([.11,-.24]);ax/=np.linalg.norm(ax);u=np.where(arm,(np.abs(x)-.2)*ax[0]+y*ax[1],y);q=np.where(arm,np.arctan2(z+.03,np.abs(x)-.185-(.555-y)*.458)*.05,np.arctan2(x,z)*.165)
    per=.052;a1=np.abs((u/per)%1-.5);a2=np.abs((q/per)%1-.5);B1=a1<.17;B2=a2<.17;dk=(B1&B2)|((B1^B2)&(b>.0));im[S&dk]=pl(sh2)[S&dk];wd=max(.0012,.62/s)/per
    for a in(a1,a2):k=S&(np.abs(a-.36)<wd)&(b>-.25);im[k]=pl(ln)[k]
    if s>300:
        f=S&(z>0)&~arm;k=f&(np.abs(x-.014)<.9/s);im[k]=(im[k]*.45).astype(np.uint8);k=f&(np.abs(x+.014)<.6/s);im[k]=(im[k]*.7).astype(np.uint8)
        for yy in np.arange(-.10,.56,.075):r=np.hypot(x,(y-yy));k=f&(r<max(.0048,1.6/s));im[k]=(240,228,200);k=f&(r>=max(.0036,1.2/s))&(r<max(.0052,2.1/s));im[k]=(70,40,34);k=f&(r<max(.0012,.7/s));im[k]=(90,60,50)
        k=S&~arm&(np.abs(y+.124)<.5/s);im[k]=(im[k]*.6).astype(np.uint8)
    if A:                                     # denim: outer seam, front crease, turned-up cuff over the shoe
        T_=(pid=='h_trou')&~d['e'];xc=np.interp(y,[-.83,-.415,0],[.17,.14,.105]);an=np.arctan2(z+.015,np.abs(x)-xc);rr=np.hypot(z+.015,np.abs(x)-xc)*s;lw=1.0 if s>300 else .75
        k=T_&(np.abs(an-.35)*rr<lw)&(y<.0);im[k]=(im[k]*.42).astype(np.uint8);k=T_&(np.abs((an-.35)*rr-lw*2)<lw*.7)&(y<.0)&((np.floor(y*s/2)%2)==0);im[k]=(214,160,84)
        cu=T_&(y<-.735);im[cu]=np.clip(im[cu]*.75+np.array([52,72,110]),0,255).astype(np.uint8);k=T_&(np.abs(y+.735)<.8/s);im[k]=(8,12,30)
    sm=(pid=='h_skinc')
    if A:
        ax_=np.abs(x);r=np.random.default_rng(3);nn=gaussian_filter(r.standard_normal((h,w)),(1.2,.5) if s>300 else (.8,.5));nn/=nn.std();be=sm&(z>-.02)&(z<.088)&(y<np.interp(ax_,[0,.028,.046,.058,.066],[.754,.755,.762,.790,.812]))&(y>np.interp(ax_,[0,.03,.055,.07],[.682,.688,.712,.75]))&~(((ax_/.024)**2+((y-.7375)/.0085)**2)<1);k=be&(nn>-.9);l=im.mean(-1)/255;im[k]=GREY[np.clip((2.4+l*8.0+nn*.7),0,9).astype(int)][k]
    return im
def small(d,im,P,pain=0.,shut=False):
    d2=dict(im=im,P=rest_to(d,P),pid=d['pid'],names=d['names'],m=d['m'],view=d['view']);face(d2,{});return d2['im']
def rest_to(d,P):return d['X0'].copy()
def keep(d,im,**k):return dict(im=im,m=d['m'],view=d['view'],**k)
def lo(P):
    f=poser(P);return min(f(np.asarray(G_(n).vertices,float),n)[:,1].min() for n in('h_shoe','h_trou'))
def ground(P):P=dict(P);r=np.array(P.get('root',(0,0,0)),float);r[1]-=lo(P)+.915;P['root']=r;return P
def LL(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def dump(n,o):pickle.dump(o,open(OUT+'a/'+n+'.pkl','wb'));print('saved',n,flush=True)
def see(I,f,bg=(40,52,48)):
    o=[]
    for im,m in I:a=im.copy();a[~m]=bg;o.append(a)
    H_=max(a.shape[0] for a in o);cv2.imwrite(OUT+'t/'+f,np.concatenate([np.pad(a,((0,H_-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1])
ST=dict(shL=(2,0,-13),shR=(2,0,13),elL=(-12,0,0),elR=(-12,0,0),neck=(3,0,0))
