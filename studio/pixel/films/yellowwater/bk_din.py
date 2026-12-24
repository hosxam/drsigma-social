"""dining room: rose walls, brass clock, white cloth; she carries a plate, then grabs the back of her head"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowwater')
from bedr import *
import bedr as BR_
Y0D='/home/claude/px/vid/yellowwater/'
G=dict(rose=hx('2a1020 441c32 602c46 7e405a 9c566e b66e82 cc8898 dea4ae ecc0c4 f6dada fdf0ee'),cream=hx('3a3040 58485a 786674 98868e b4a4a8 ccbec0 dfd4d2 eee6e0 f8f2ec fefcf8 ffffff'),
 green=hx('06180e 0c2c1a 144428 1e5e36 2c7a48 429660 66b080 90c8a2 bcdec4 e2f2e4 ffffff'),slate=hx('101218 1a1e28 283040 384258 4a5670 607088 7c8ca2 9caaba bcc8d2 dce4e8 f6f8fa'),
 brass=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff'),blue=hx('0a1838 122a5c 1c4284 2c60ac 4482cc 68a6e2 92c6f0 bce0f8 dcf0fc f2faff ffffff'),
 white=hx('343a54 545c78 7a829c 9ca4ba bac0d0 d2d6e0 e4e6ec f2f2f4 fcfbfa ffffff ffffff'),floor=hx('140c18 241828 362638 4a364a 604a5e 786074 927a8a ac96a0 c4b2b6 dcced0 f2eaea'),leaf=P2['leaf'],hair=P2['hair'])
WZ0=-1.05;TY=.045;CK=np.array([.255,1.045,WZ0+.03])
PLA=[((-1.6,1.9,1.5),2.3,.25),((1.5,1.6,1.2),1.6,.35),((.35,1.5,.2),1.0,.3)]     # window, fill, evening lamp
def rmesh(m,R,t):return trimesh.Trimesh(np.asarray(m.vertices)@np.asarray(R).T+np.array(t),m.faces,process=False)
PLP=[(.001,0),(.060,0),(.066,.004),(.105,.020),(.108,.0225),(.104,.0225),(.064,.008),(.001,.006)]
def plate(R=np.eye(3),t=(0,0,0)):
    a=rmesh(lathe(PLP,64),R,t);rg=rmesh(lathe([(.088,.0165),(.099,.0205),(.0985,.0212),(.0875,.0172)],64),R,t);r2=rmesh(lathe([(.056,.0075),(.060,.0085),(.0595,.0092),(.0555,.0082)],64),R,t);return [(a,None,G['white'],'gloss','plate'),(cat(rg,r2),None,G['blue'],'x','ring')]
def room():
    P=[(BX(-1.6,1.6,FL_-.05,FL_,WZ0,1.6),None,G['floor'],'floor','floor'),(BX(-1.6,1.6,.42,2.4,WZ0-.05,WZ0),None,G['rose'],'wall','wall')]
    st=[BX(x-.012,x+.012,.46,2.4,WZ0,WZ0+.003) for x in np.arange(-1.5,1.55,.125)];P.append((cat(*st),None,G['rose']*.90,'x','strp'))
    P.append((cat(BX(-1.6,1.6,FL_,.42,WZ0-.05,WZ0),BX(-1.6,1.6,.40,.445,WZ0,WZ0+.03),*[rbox(x,x+.30,-.30,.33,WZ0,WZ0+.012,.005,2) for x in np.arange(-1.5,1.5,.36)]),None,G['cream'],'x','dado'))
    x,y,z=CK;P.append((cyl((x,y,z-.02),(x,y,z+.025),.152,64),None,G['brass'],'gloss','ck'));P.append((cyl((x,y,z+.025),(x,y,z+.027),.132,64),None,G['white'],'flatc','cface'))
    for px,py,s in((-.31,1.12,.95),(-.345,.83,.72)):P+=[(rmesh(q[0],rot(90,0,0)*s,(px,py,WZ0+.01)),)+q[1:] for q in plate()]
    # table with a white cloth
    cl=grid(lambda u,v:(lp(-1.0,1.0,u),TY-.55*max(0,v-.62)/.38+.004*np.sin(u*40+v*9)+0,min(.62,lp(-.02,1.05,v))+(.02*np.sin(u*46)+.012*np.sin(u*21))*max(0,v-.62)/.38+.02*(v>.6)),160,60);P.append((cl,None,G['cream'],'cloth','cloth'))
    P.append((cat(BX(-.95,.95,TY-.04,TY-.012,.02,.58)),None,P2['beam'],'x','tab'))
    hm=grid(lambda u,v:(lp(-1.0,1.0,u),TY+.003,lp(.52,.548,v)),40,3);P.append((hm,None,G['green'],'x','hem'))
    # water jug and glasses, a small stack of plates
    jx,jz=.25,.20;P.append((lathe([(.001,0),(.052,0),(.062,.05),(.060,.12),(.044,.19),(.048,.225),(.044,.225),(.040,.19),(.055,.12),(.001,.12)],40,None,(jx,TY,jz)),None,G['blue'],'gloss','jug'));C_=np.array([(jx+.045,TY+.20,jz),(jx+.105,TY+.19,jz),(jx+.105,TY+.10,jz),(jx+.058,TY+.07,jz)]);P.append((cat(*[cyl(a,b,.007) for a,b in zip(C_,C_[1:])],*[ball(q,(.007,)*3) for q in C_]),None,G['blue'],'gloss','jh'))
    P.append((cat(*[lathe([(.001,0),(.026,0),(.031,.085),(.028,.085),(.024,.006),(.001,.006)],28,None,(gx,TY,gz)) for gx,gz in((.11,.30),(.155,.10))]),None,G['blue'],'gloss','gls'))
    for i in range(4):P+=[(q[0],)+q[1:] for q in plate(rot(0,20*i,0),(-.36,TY+i*.0135,.20))]
    return P
def her(P):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,G['green'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,G['slate'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>.46],process=False);v=np.asarray(q.vertices,float);sh_=1-.30*ss_(-v[:,1],-.555,-.48)[:,None]*(np.abs(v[:,:1])<.17);v2=v.copy();v2[:,2:]=-.02+(v[:,2:]+.02)*sh_;R.append((trimesh.Trimesh(poser(P)(v2,'b_tee'),q.faces,process=False),v,G['slate'],'cloth','top'));r=robe(P)
    if 'waist' in P and abs(P['waist'][0])>1:           # let the dress follow the bend
        v=np.asarray(r[1],float);w=ss_(v[:,1],.03,.26)[:,None];M=rot(*P['waist']);j=np.array(J['waist']);u=v*(1-w)+((v-j)@M.T+j)*w;R0=rot(*P.get('rroot',(0,0,0)));r=(trimesh.Trimesh(P['sc']*(u@R0.T)+np.array(P['root']),r[0].faces,process=False),r[1])
    R.append((r[0],r[1],G['slate'],'cloth','robe'));return R
def back(P,target,side='L',nrm=(0,0,-1),across=(0,1,.2),dn=.35):
    """palm on the back of the head"""
    s=-1 if side=='R' else 1;H_=BR_._c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);A=np.stack([wr,lp(wr,tip,.55),tip]);n=np.array(nrm,float)
    tg=poser(P)(np.array([target,np.array(target)+n*.1,np.array(target)+np.array(across,float)*.1]),'f_skin');nn=tg[1]-tg[0];nn/=np.linalg.norm(nn);ac=tg[2]-tg[0];ac/=np.linalg.norm(ac);ej=np.array([[.295*s,.31,-.03]])
    x0=np.array([-120,0,30*s,-120,30*s,0,0],float)
    def f(x):
        PP=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}));q=PP(A,'h_skinc');d=q[2]-q[0];d/=np.linalg.norm(d);e=PP(ej,'h_skinc')[0];return 900*((q[1]-tg[0])**2).sum()+dn*(1-d@ac)+.00002*((x-x0)**2).sum()+2.*max(0,-(q[0]-tg[0])@nn)+1.2*max(0,.10-(e-tg[0])[0]*(1 if s>0 else -1))
    r=min((minimize(f,x0+np.random.default_rng(i).normal(0,28,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=2600,maxfev=2600,adaptive=True)) for i in range(5)),key=lambda r:r.fun);x=r.x;print('back',round(r.fun,4),x.round(0).tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
CAM=camera(0,7,352,(.0,.555,0))
STN=dict(root=(-.10,FL_+.86*.97,-.22),rroot=(0,-30,0),shL=(2,0,-13),shR=(2,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(6,0,0),waist=(2,0,0))
R30=rot(0,-30,0)
def holding(b=0.):
    P=dict(STN,neck=(12+b,0,0));c=np.array(P['root'])+R30@np.array([0,.23+b*.002,.30]);PC=c
    P=hold(P,c+R30@np.array([.115,-.012,-.01]),'L',down=tuple(R30@np.array([-.75,.05,.55])));P=hold(P,c+R30@np.array([-.115,-.012,-.01]),'R',down=tuple(R30@np.array([.75,.05,.55])));return P,PC
def shot(ps,cam,e,mouth=0.,brow=-.3,aon=12,gaze=0.,gy=0.,w=300):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLA,w=w);paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);nm=np.array(d['names']+['']);A=d['A'];d['e']=d['e']&~(np.isin(nm[d['pid']],['top','robe'])&(A[...,1]>.42)&(A[...,1]<.535)&(np.abs(A[...,0])<.165))
    e_=d['e'];o={}
    for k,L,c,amb in(('d',d['PL'][0]*1.5,(.95,.84,.70),(.44,.42,.50)),('n',d['PL'][1]*1.1,(.20,.26,.52),(.20,.19,.36)),('l',d['PL'][2]*1.2,(1.0,.66,.36),(.02,.01,.0))):
        a=pal_(d,.20+.62*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e_]=a[e_]*.12+np.array([16,6,16]);o[k]=np.clip(a,0,255).astype(np.uint8)
    return o
PC2=lambda c:proj(CAM,np.array(c))[:2]
if __name__=='__main__':
    T='test' in sys.argv;aon=4 if T else 14;base=room();t0=time.time();o={}
    P0,c=holding();o['c']=PC2(c);o['ck']=PC2(CK+[0,0,.027]);o['ckr']=.132*352;o['ty']=PC2((0,TY,.25))[1]
    o['empty']=shot(base,CAM,1.,aon=aon)
    ho=[P0] if T else [P0,holding(2.)[0]]
    o['hold']=[shot(base+her(P),CAM,.9,.0,-.1,aon=aon,gy=-.002) for P in ho]
    g=dict(STN,neck=(24,0,0),waist=(12,0,0),shR=(-30,0,18),elR=(-60,0,0));gL=back(g,(.035,.80,-.155));gB=back(gL,(-.05,.77,-.15),'R')
    pickle.dump((P0,gB),open(A_+'poses.pkl','wb'))
    for q in(() if T else (.3,.62)):o.setdefault('go',[]).append(shot(base+her(mix(P0,gB,q)),CAM,.5,.4,-.8,aon=aon))
    o['grab']=[]
    for a in((0,) if T else (0,3,6)):P=dict(gB,neck=(24+a,0,0),waist=(12+a*.6,0,0));o['grab'].append(shot(base+her(P),CAM,.0,.55,-1.,aon=aon))
    # the plate alone, tumbling
    pl=[];cp=camera(0,7,352,(0,0,0))
    for i in range(8):d=render(plate(rot(18+i*22,0,i*9)),cp,w=130,h=130,aon=10,aol=.1,edge=.012,pls=[((-1.6,1.4,1.5),3.,.25)]);a=pal_(d,.26+.62*d['v']);a[d['e']]=(20,16,34);pl.append((np.clip(a,0,255).astype(np.uint8),d['m']))
    o['plate']=pl;pickle.dump(o,open(A_+'din.pkl','wb'));print(time.time()-t0)
    add=lambda q,n=0.,l=0.:np.clip(q['d']*(1-n)+q['n']*n+q['l']*l*1.,0,255).astype(np.uint8)
    L=[add(o['hold'][0]),add(o['grab'][0]),add(o['grab'][0],1,1)];cv2.imwrite(Y0D+'v/din.png',np.concatenate(L,1)[...,::-1])
