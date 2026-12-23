"""inside the almond: a watch-post in living tissue, with a brass bell, a round window, a desk and a night watchman"""
from world import *
CC=dict(yaw=-16,pitch=9,ppm=150.,cen=(.0,FL+1.60,0),w=300,h=520)
P2.update(flesh=hx('1c0614 300a24 4a1236 681e48 882e58 a64468 c0607a d68490 e8aaac f6d0ca fff0ea'),neu=hx('3a1a06 6a340c 985414 c47a24 e4a23e f8c866 ffe298 fff2c6 fffae6 ffffff ffffff'),
 navy=hx('050812 0a1020 101a32 182646 22345c 2e4676 3e5a90 5674aa 7894c4 a4b8dc d8e2f2'),black=hx('040408 08080e 0e0e18 161622 20202e 2c2c3e 3c3c50 52526a 74748c a0a0b4 dcdce8'),paper=hx('4a3a2a 6e5a42 927a5a b49a74 ceb892 e0ceaa ecdec0 f4ead2 faf4e4 ffffff ffffff'))
def wallg(u,v):
    a=lp_(-1.75,1.75,u);y=lp_(FL-.15,3.1,v);t=np.clip((y-FL)/3.5,0,1);r=1.55*math.sqrt(max(.02,1-((t-.36)/.80)**2));x=r*math.sin(a)*1.02;z=.25-r*1.0*math.cos(a);return (x,y,z)
m=grid(wallg,240,220);v=np.asarray(m.vertices).copy();n=m.vertex_normals.copy();c=np.array([0,1.,.25]);s=np.sign(np.einsum('ij,ij->i',c-v,n))[:,None];n=n*s
fold=np.abs(vn(v*np.array([1,1.5,1]),3.3,4)+.35*vn(v,8,2));v+=n*(.16*np.clip(fold*1.6,0,1)+.02*vn(v,24,6)-.06)[:,None];m.vertices=v;add_('c_wall',m,'flesh','wet')
m=grid(lambda u,v:(lp_(-2.2,2.2,u),FL,lp_(-1.7,2.4,v)),150,130);v=np.asarray(m.vertices).copy();v[:,1]+=.030*vn(v,5,3)+.012*vn(v,16,5)-.02;m.vertices=v;add_('c_floor',m,'flesh','wet')
def tubev(P,r,n=10):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def neuron(u0,v0,seed,L=.30,nb=6):
    """nerve cell lying on the wall, branches follow it"""
    r=np.random.default_rng(seed);W_=np.asarray(O._C['c_wall'][0][1].vertices).reshape(240,220,3)
    def at(u,v):i,j=np.clip(u*239,0,238.9),np.clip(v*219,0,218.9);a,b=int(i),int(j);p=W_[a,b];d=np.array([0,1.,.25])-p;return p+d/np.linalg.norm(d)*.035
    M=[ball_(at(u0,v0),(.060,.075,.055))]
    def br(u,v,a,l,w,dep):
        P=[at(u,v)];k=14
        for i in range(k):a+=r.normal(0,.22);u+=math.cos(a)*l/k*.30;v+=math.sin(a)*l/k*.42;P.append(at(u,v))
        P=np.array(P);P=np.stack([gaussian_filter(P[:,i],1.2,mode='nearest') for i in range(3)],1);M.append(tubev(P,np.linspace(w,w*.45,len(P))))
        if dep:
            for s in(-1,1):br(u,v,a+s*r.uniform(.35,.8),l*.62,w*.5,dep-1)
    for i in range(nb):br(u0,v0,i*2*math.pi/nb+r.uniform(-.3,.3),L*r.uniform(.8,1.3),.020,2)
    return cat(*M)
def ball_(c,r):m=trimesh.creation.icosphere(3);return trimesh.Trimesh(m.vertices*np.array(r)+np.array(c),m.faces,process=False)
add_('c_neu',cat(neuron(.62,.70,1),neuron(.30,.74,2),neuron(.74,.38,5,.26),neuron(.44,.44,7,.24)),'neu','smooth')
WX,WY,WR=-.50,FL+1.98,.32;WZ_=-.92
def ringm(cx,cy,z,r0,r1,d,n=48):return fan(cx,cy,r0,r1,z,z+d,0,2*math.pi,n)
add_('c_win',cat(ringm(WX,WY,WZ_,WR,WR+.07,.12),ringm(WX,WY,WZ_,WR+.02,WR+.045,.15),*[ball_((WX+(WR+.035)*math.cos(a),WY+(WR+.035)*math.sin(a),WZ_+.15),(.016,)*3) for a in np.arange(8)*math.pi/4+.2]),'brass','cartilage')
add_('c_glass',fan(WX,WY,.001,WR,WZ_+.02,WZ_+.03,0,2*math.pi,48),'glass')
BXc,BYc,BZc=.16,FL+3.05,-.25
add_('c_arm',cat(cyl((BXc-.0,BYc+.03,-1.3),(BXc,BYc+.03,BZc+.10),.028),cyl((BXc-.13,BYc+.0,BZc),(BXc+.13,BYc+.0,BZc),.020)),'brass','cartilage')
SETC=['c_wall','c_floor','c_neu','c_win','c_glass','c_arm']
def bellm(k,ang):
    P=[(.001,0),(.030,-.0),(.045,-.035),(.055,-.05),(.085,-.075),(.105,-.13),(.115,-.20),(.130,-.27),(.165,-.335),(.190,-.365),(.192,-.385),(.170,-.385),(.12,-.30),(.09,-.16),(.001,-.12)];m=lathe(P,(0,0,0),40);bands=cat(*[lathe([(r,y+.008),(r+.008,y),(r,y-.008)],(0,0,0),40) for r,y in((.117,-.21),(.146,-.30))]);c=cat(cyl((0,-.1,0),(0,-.38,0),.010),ball_((0,-.40,0),(.036,.040,.036)))
    R=rot(0,0,ang);Rc=rot(0,0,ang*.35);o=np.array([BXc,BYc,BZc])
    for q,Q,nm,pal,st in((m,R,'b_bell','brass','cartilage'),(bands,R,'b_band','brass','cartilage'),(c,Rc,'b_clap','black','cartilage')):q=q.copy();q.vertices=(np.asarray(q.vertices)*k)@Q.T+o;add_(nm,q,pal,st)
BELL=['b_bell','b_band','b_clap']
DX,DZ=-.52,.42;DT=FL+.80
add_('d_desk',cat(rbox(DX-.56,DX+.56,DT-.05,DT,DZ-.30,DZ+.30,.012,2),rbox(DX-.52,DX-.16,FL,DT-.05,DZ-.26,DZ+.26,.01,2),rbox(DX+.16,DX+.52,FL,DT-.05,DZ-.26,DZ+.26,.01,2),*[rbox(DX+q-.14,DX+q+.14,FL+.06+.23*j,FL+.26+.23*j,DZ+.26,DZ+.28,.008,2) for q in(-.34,.34) for j in range(3)]),'wal','bone')
add_('d_knob',cat(*[ball_((DX+q,FL+.16+.23*j,DZ+.295),(.018,)*3) for q in(-.34,.34) for j in range(3)]),'brass','cartilage')
def pagem(s):
    def f(u,v):x=u*.21;return (DX+.16+s*x,DT+.012+.030*math.sin(math.pi*min(1,u*1.05))**.7,DZ-.02+lp_(-.15,.15,v))
    return grid(f,20,10)
add_('d_page',cat(pagem(1),pagem(-1)),'paper');add_('d_cov',rbox(DX+.16-.225,DX+.16+.225,DT,DT+.012,DZ-.185,DZ+.145,.004,1),'rust')
LPX,LPZ=DX-.36,DZ+.02
add_('d_lamp',cat(lathe([(.001,0),(.085,0),(.085,.03),(.05,.045),(.05,.06),(.07,.07)],(LPX,DT,LPZ)),lathe([(.075,.27),(.06,.31),(.03,.33),(.001,.34)],(LPX,DT,LPZ)),*[cyl((LPX+.066*math.cos(a),DT+.06,LPZ+.066*math.sin(a)),(LPX+.066*math.cos(a),DT+.28,LPZ+.066*math.sin(a)),.006) for a in np.arange(5)*2*math.pi/5+.3],fan(LPX,DT+.33,.055,.065,LPZ-.004,LPZ+.004,0,math.pi)),'brass','cartilage')
add_('d_glow',lathe([(.001,.07),(.045,.08),(.055,.16),(.04,.25),(.001,.27)],(LPX,DT,LPZ)),'glass')
DESK=['d_desk','d_knob','d_page','d_cov','d_lamp','d_glow']
# the watchman
def zf(x,y):v=SKN.vertices;k=(np.abs(v[:,0]-x)<.02)&(np.abs(v[:,1]-y)<.02);return v[k,2].max()
CR=np.array([0,.838,-.012])
add_('h_helm',lathe([(.100,.0),(.104,.03),(.112,.05),(.140,.085),(.146,.10),(.135,.112),(.06,.122),(.001,.124)],CR,44),'navy','bone')
def visor():
    def f(u,v):a=lp_(-1.15,1.15,u);r=.100+.058*v*math.cos(a*1.1)**.6;return (r*math.sin(a),CR[1]+.006-.030*v,CR[2]+r*math.cos(a)*1.10)
    g=grid(f,40,8);h=g.copy();h.vertices=h.vertices-np.array([0,.006,0]);return cat(g,h)
add_('h_vis',cat(visor(),lathe([(.103,.002),(.108,.012),(.108,.026),(.104,.034)],CR,44)),'black','cartilage')
add_('h_bdg',cat(ball_((0,CR[1]+.062,CR[2]+.122),(.020,.022,.010)),lathe([(.1085,.026),(.1115,.030),(.1085,.034)],CR,44)),'brass','cartilage')
_mo=[]
for s in(-1,1):
    P=[(s*x,.7565-.10*x-1.8*x*x,.0) for x in np.linspace(.001,.034,9)];P=np.array(P);P[:,2]=[zf(p[0],.755)+.002-1.0*abs(p[0])**1.5*0 for p in P];_mo.append(tubev(P,.0062*np.linspace(1,.45,9)**.8))
add_('h_mou',cat(*_mo),HAIRG,'x')
_bt=[ball_((s*.05,y,zf(s*.05,y)+.020),(.0135,.0135,.008)) for s in(-1,1) for y in(.16,.25,.34,.43,.50)]
add_('h_btn',cat(*_bt),'brass','cartilage')
add_('h_belt',shell(lambda c:tors(c)&(c[:,1]>.085)&(c[:,1]<.125),.027,2),'black','cartilage')
MAN_W=[LAY[n] for n in('h_helm','h_vis','h_bdg','h_mou','h_btn','h_belt')]+who('navy','navy',HAIRG,(P_['skin'].astype(float)*.72+P_['skindark']*.28).astype(np.uint8),'black')
LAMP=np.array([LPX,DT+.17,LPZ])
def lit(d,amb=(.56,.50,.74),k=1.):
    X=d['P'].astype(float);r=np.linalg.norm(X-LAMP,axis=-1);g=(1/(1+(r/.62)**2))[...,None];w=np.exp(-((X-np.array([WX,WY,WZ_+.25]))**2).sum(-1)/(2*.42**2))[...,None];F=d['im']*(np.array(amb)+k*g*np.array([1.05,.66,.22])+w*np.array([.16,.30,.26]));nm=np.array(d['names']+['']);p=nm[d['pid']];q=np.isin(p,['d_glow']);F[q]=(255,228,150);n=vn(X,16,5);q=(p=='c_wall')|(p=='c_floor');ve=q&(np.abs(vn(X,4.2,8)+.4*vn(X,11,3))<.035);F[ve]=F[ve]*np.array([1.35,.80,.85])
    q=p=='d_page'
    if q.any():ln=(np.abs(((X[...,2])/.034)%1-.5)>.36)&(np.abs(np.abs(X[...,0]-DX-.16)-.105)<.085);F[q&ln]*=.55
    d['im']=np.clip(F,0,255).astype(np.uint8);return d
UPR=lambda k:dict(shR=(lp_(-168,-118,k),0,lp_(6,14,k)),elR=(lp_(-6,-62,k),0,0),twR=60)
if __name__=='__main__':
    import time;t0=time.time()
    def sv(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,round(time.time()-t0),flush=True)
    A=sys.argv[1:] or ['set','bell','desk','men']
    if 'set' in A:
        d=lit(sprw(SETC,CC,20));nm=np.array(d['names']+['']);p=nm[d['pid']];sv('c_set',dict(im=d['im'],glass=p=='c_glass',win=[float(a) for a in pj(CC,(WX,WY,WZ_))],wr=WR*150,neu=p=='c_neu',piv=[float(a) for a in pj(CC,(BXc,BYc,BZc))]))
    if 'bell' in A:
        o={}
        for k in(1.,1.4,1.85):
            for a in(-33,-22,-11,0,11,22,33):bellm(k,a);d=lit(sprw(BELL,CC,10),(.80,.72,.80));ys,xs=np.nonzero(d['m']);b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o[(k,a)]=dict(im=d['im'][b],m=d['m'][b],x=int(xs.min()),y=int(ys.min()),clap=[float(q) for q in pj(CC,np.array([BXc,BYc,BZc])+(np.array([0,-.44*k,0])@rot(0,0,a*.35).T))])
        sv('c_bell',o)
    if 'desk' in A:
        o={}
        for n,c in(('CC',CC),('CL2',dict(CC,ppm=270.,cen=(-.30,FL+1.22,.2)))):
            d=lit(sprw(DESK,c,14),(.62,.54,.70));o[n]=keepd=dict(im=d['im'],m=d['m'],lamp=[float(a) for a in pj(c,LAMP)],book=[float(a) for a in pj(c,(DX+.16,DT+.02,DZ))]);
            if n=='CL2':e=lit(sprw(SETC,c,14));o['bg2']=e['im']
        sv('c_desk',o)
    def M_(P,c=CC,w=230,h=330,mo=0.,op=1.,br=0.,hand='R',**k):
        q=person(P,c,L=MAN_W,w=w,h=h,open=op,mouth=mo,brow=br,**k);r=np.array(P['root'],float);cen=(r[0],r[1]+.06+k.get('dy',0),r[2]);v=poser(P)(np.array([[-.41,.05,.01]]),'h_skinc')[0];cc=dict(c,cen=cen,w=w,h=h);a,b=pj(cc,v);q['hand']=(float(a-w/2),float(b-h/2))
        # lantern light on him
        return q
    if 'men' in A:
        o={};MX,MZ=.40,-.02
        o['look']=[M_(stand(y,x=MX,z=MZ,neck=(nk,(y+58)*.0-10,0))) for y,nk in((10,16),(-14,6),(-40,-6),(-40,-8))]
        o['ring']=[M_(dict(stand(-24,x=MX,z=MZ,neck=(-12+10*k,0,0),lean=-6+16*k,h=.797-.03*k),**UPR(k)),mo=.5,br=.6) for k in(.5-.5*np.cos(np.arange(8)*math.pi/7))]
        W2=dict(ppm=270.,cen=(-.30,FL+1.22,.2));c2=dict(CC,**W2)
        WRt=lambda i:dict(shR=(-44,0,12),elR=(-52+3*(i%2),16-6*(i%3),-22),twR=20,shL=(-34,0,-8),elL=(-62,-20,16),twL=20)
        o['write']=[M_(stand(8,x=-.32,z=.02,lean=26,neck=(22,3*(i%2),0),arms=WRt(i)),c2,w=300,h=520,dy=.30,op=.55) for i in range(4)]
        YN=lambda k:dict(shR=(-52*k,0,8),elR=(-126*k,0,-34*k),twR=20,shL=(4,0,-9),elL=(-16,0,0),twL=85)
        o['yawn']=[M_(stand(4,x=.10,z=.02,lean=-5*k,neck=(4-20*k,0,4*k),arms=mix(SW,YN(1),k)),c2,w=300,h=520,dy=.30,op=1-.98*min(1,k*1.4),mo=1.35*k) for k in(0,.25,.5,.75,1.)]
        sv('c_men',o)
    L_=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'));S=L_('c_set');B_=L_('c_bell');D_=L_('c_desk');Mn=L_('c_men')
    def pst(im,q):
        h,w=q['m'].shape;h=min(h,520-q['y']);r=im[q['y']:q['y']+h,q['x']:q['x']+w];r[q['m'][:h]]=q['im'][:h][q['m'][:h]];return im
    def dk(im,n='CC'):q=D_[n];im[q['m']]=q['im'][q['m']];return im
    show_([dk(comp(pst(S['im'].copy(),B_[(1.,0)]),Mn['look'][2])),dk(comp(pst(S['im'].copy(),B_[(1.85,22)]),Mn['ring'][0])),dk(comp(S['im'].copy(),Mn['ring'][7])),dk(comp(D_['bg2'].copy(),Mn['write'][0]),'CL2'),dk(comp(D_['bg2'].copy(),Mn['yawn'][4]),'CL2')],'ch.png')
