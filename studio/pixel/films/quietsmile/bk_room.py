"""the children's clinic in the evening: father with the car seat, mother (hijab) holding him, doctor (hijab, coat) with a raised palm"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietsmile')
from ppl import *
import ppl
import baby as B
HERE='/home/claude/px/vid/quietsmile/'
U_=dict(apr=hx('2a0e1c 441826 622630 803a3a 9c5044 b4684e c8805a d8986a e6b080 f0c69c f8dcbc'),plum=hx('0e0618 1c0c2c 2c1544 3e205c 522c74 683c8a 80529e 9a6eb2 b692c8 d2b8dc ece0f2'),lino=hx('160c1e 281630 3c2444 523458 68486c 806080 987a94 b098aa c8b6c0 dcd0d8 f0eaee'),
 rasp=hx('2a0416 4c0a28 721440 962456 b43a6c cc5884 de7c9c eca2b6 f6c6d0 fce2e6 fff4f4'),teal=hx('031a1e 062e34 0c464c 146066 207a7e 349496 54aeac 7ec8c2 aadcd6 d2eeea f2fbf9'),burg=hx('1c0610 340c1c 50142a 6e2038 8a2e48 a4425a bc5e70 d08088 e2a6a8 f0ccca fcecea'),
 slate=hx('0c1020 161e34 22304c 304466 405a80 547298 6e8cae 8ea8c4 b0c4d8 d2deea f2f6fa'),ash=hx('14161e 22262e 343a44 4a525e 626c7a 7e8896 9aa4b0 b6bec8 ced4dc e6eaee fafcfc'),seat=hx('08180c 10301a 1a4a28 266638 36824a 4c9e60 6cb67c 92cc9c b8e0be dcf0de f6fcf6'),
 sun=hx('4a2806 7a460c a86a14 d09024 eab03c f8ca5c fede84 ffecac fff6d0 fffbe8 ffffff'),gold=PC['yel'],wood=P2['beam'])
WHO['M']=dict(sk=SKB,hj=U_['teal'],dr=U_['burg'],sc=.97,sx=.80);WHO['D']=dict(sk=SKH,hj=hx('4a3a4c 6a5668 8a7484 a8929e c4aeb6 dac6ca eadadA f4e8e6 fbf4f0 fffcf8 ffffff'),dr=U_['rasp'],sc=.98,sx=.82)
def coat(P):
    """open white coat to the knee over the dress"""
    ys=np.linspace(.605,-.42,70);th=np.linspace(np.radians(17),np.radians(343),92);V=[];
    for y in ys:
        rx=np.interp(y,[-.42,-.2,0,.2,.35,.5,.56,.605],[.292,.272,.250,.236,.226,.212,.186,.125]);rz=np.interp(y,[-.42,-.2,0,.2,.4,.5,.56,.605],[.246,.232,.212,.196,.182,.160,.134,.10]);lo=ss_(np.array(y),.25,-.4);f=(.010*np.sin(th*8+y*3)+.006*np.sin(th*15-y*6))*(lo+.2);g=1+.03*lo
        V.append(np.stack([(rx+f)*np.sin(th)*g,np.full_like(th,y),(rz+f)*np.cos(th)*g-.015],1))
    n,m=len(ys),len(th);V=np.concatenate(V);F=[]
    for i in range(n-1):
        for j in range(m-1):a=i*m+j;F+=[[a,a+1,a+m],[a+1,a+m+1,a+m]]
    v=V;w=np.array(P.get('waist',(0,0,0)),float);u=v.copy();k=ss_(v[:,1],.0,.30)[:,None];j=np.array(J['waist']);u=u*(1-k)+((u-j)@rot(*w).T+j)*k
    return (trimesh.Trimesh(P['sc']*(u@rot(*P['rroot']).T)+np.array(P['root'],float),np.array(F),process=False),v,COAT,'cloth','coat')
def doctor(P,ph=0):
    r,P=W('D',P,ph,0.);r=[q if 'm_slv' not in q[4] else q[:2]+(COAT,)+q[3:] for q in r];r=[q for q in r if not q[4].startswith('yoke')];m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>.40],process=False);v=np.asarray(q.vertices,float);r.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,COAT,'cloth','cyoke'));r.append(coat(P))
    f=poser(P);p=f(np.array([(.085,.36,.19)],float),'b_tee')[0];R0=rot(*P['rroot']);b=rbox(-.030,.030,-.045,.045,-.006,.006,.004,2);r.append((trimesh.Trimesh(np.asarray(b.vertices)@R0.T+p,b.faces,process=False),None,U_['teal'],'x','badge'));return r,P
def carrier(c,ry=0,sc=1.):
    """baby car seat: shell, soft lining, carry handle. c = grip point"""
    R0=rot(0,ry,0);H=.46;o=[]
    def sh(off):
        def f(u,v):
            z=lp(-.36,.36,u);a=math.radians(lp(-104,104,v));w=(.215-off)*(1-abs(2*u-1)**5*.35);d=(.20-off)*(1-abs(2*u-1)**4*.45);y0=-.045+.12*((2*u-1)**2)+.10*max(0,-(2*u-1));return (w*math.sin(a)*1.02,y0-d*math.cos(a)+.05*abs(math.sin(a))**6,z)
        return grid(f,60,44)
    a=np.linspace(0,math.pi,30);hd=[cyl((.225*math.cos(p),H*math.sin(p)**.75,.02),(.225*math.cos(q),H*math.sin(q)**.75,.02),.017,10) for p,q in zip(a,a[1:])]
    T=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-np.array([0,H,.02]))*sc@R0.T+np.array(c),m.faces,process=False)
    o.append((T(sh(0)),None,U_['ash'],'gloss','cshell'));o.append((T(sh(.022)),None,U_['seat'],'cloth','cpad'));o.append((T(cat(*hd)),None,U_['ash'],'gloss','chandle'));o.append((T(cat(rbox(-.12,.12,-.12,-.02,-.30,-.18,.04,4))),None,U_['sun'],'cloth','cpil'));o.append((T(cat(cyl((-.09,-.05,-.12),(-.02,-.17,.10),.012,8),cyl((.09,-.05,-.12),(.02,-.17,.10),.012,8))),None,P2['dark'],'x','strap'));o.append((T(ball((0,-.165,.10),(.035,.03,.025))),None,PC['red'],'gloss','buck'));return o
BS=.075
def bab(root,R0,ph=0.,sm=1.,lid=0.,p=.42,turn=0,roll=0):
    """the same baby as in the big pictures"""
    B.SMILE=sm;B.JAW=.32*sm;(a,b),_=B.body(p,ph,.5);o=[];piv=np.array([0,3.4,0.]);T=lambda v:((np.asarray(v)-piv)*BS)@R0.T+np.array(root);V=B.head(0,lid,turn,0,roll)-np.array([0,B.DROP,0]);k=(B.V0[:,1]>5.55)&((np.abs(B.V0[:,0])<.55)|(B.V0[:,1]>6.15));f=B.FB[k[B.FB].all(1)];tg=B.TG[f].all(1);SU=hx('0c1440 16246a 223a96 3354be 4c74da 74a0ee a8c8f8 dcecff ffffff')
    SKN_=hx('4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2')
    o.append((trimesh.Trimesh(T(a[0]),a[1],process=False),a[0],SU,'cloth','b_suit'));o.append((trimesh.Trimesh(T(b[0]),b[1],process=False),b[0],SKN_,'skin','b_hand'));o.append((trimesh.Trimesh(T(V),f[~tg],process=False),B.V0,SKN_,'x','b_face'))
    for v,ff,d in B.eyes(turn,0,roll):o.append((trimesh.Trimesh(T(v-np.array([0,B.DROP,0])),ff,process=False),d,SKN_,'x','b_eye'))
    return o,T
def paintbaby(im,d,sm=1.,lid=0.):
    nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];h=p=='b_face';ax=np.abs(x);im=im.astype(float);r=np.random.default_rng(3)
    k=h&(y>7.95-.42*ss_(ax,.45,.8)-.9*ss_(-z,-.55,.1))&~((ax>.8)&(y<7.45))&(r.random(x.shape)<.35);im[k]=im[k]*.72
    k=p=='b_eye'
    if lid<.5:im[k]=(246,240,232);im[k&(np.hypot(x,y)<.66)&(z>0)]=(44,22,16);im[k&(np.hypot(x+.3,y-.3)<.28)&(z>0)]=(255,255,255)
    else:im[k&(np.abs(y)<.25)]=(80,34,28)
    k=h&(z>.9)&(np.abs(y-7.56)<.050)&(ax>.14)&(ax<.46);im[k]=im[k]*.6+np.array([60,30,20])*.4
    k=h&(np.exp(-(((ax-.45)/.17)**2+((y-6.88)/.15)**2))>.45)&(z>.8);im[k]=im[k]*np.array([1.03,.80,.80])
    my=6.6075;u=ax/.258;thr=np.where(y<6.53,1.455,1.50)-1.6*x*x;ins=h&(sm>.2)&(z<thr)&(ax<.255)&(y>6.40)&(y<6.97)&(z>.0);lp_=h&~ins&(z>1.25)&(u<1)&(np.abs(y-my)<.10);im[lp_]=(204,92,92);im[ins]=(120,30,44)
    if sm<.2:im[h&(np.abs(y-my)<.035)&(u<1)&(z>1.2)]=(120,44,48)
    k=p=='b_suit';q=k&(x**2<.006)&(y>3.4)&(z>.3);im[q]=(250,232,140);sx=(x*1.3+np.floor(y*1.3)%2*.5)%1-.5;sy=(y*1.3)%1-.5;q=k&(np.hypot(sx,sy)<.13);im[q]=(250,236,160);return np.clip(im,0,255).astype(np.uint8)
FL_=-.915;ZW=-1.25;WX=(-.98,-.30,.36,1.12)
def clinic():
    P=[(BX(-2.2,2.2,FL_-.05,FL_,ZW,2.0),None,U_['lino'],'floor','floor')];a,b,y0,y1=WX
    P.append((cat(BX(-2.2,a,.02,2.4,ZW-.06,ZW),BX(b,2.2,.02,2.4,ZW-.06,ZW),BX(a,b,.02,y0,ZW-.06,ZW),BX(a,b,y1,2.4,ZW-.06,ZW)),None,U_['apr'],'wall','wall'));P.append((BX(-2.2,2.2,FL_,.02,ZW-.06,ZW),None,U_['plum'],'wall','dado'));P.append((cat(BX(-2.2,2.2,-.01,.045,ZW,ZW+.025),BX(-2.2,2.2,FL_,FL_+.09,ZW,ZW+.02)),None,PL_['linen'],'x','rail'))
    P.append((cat(BX(a-.045,a,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(b,b+.045,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(a,b,y1,y1+.045,ZW-.05,ZW+.03),BX(a-.08,b+.08,y0-.05,y0,ZW-.05,ZW+.08),BX((a+b)/2-.012,(a+b)/2+.012,y0,y1,ZW-.05,ZW),BX(a,b,(y0+y1)/2-.012,(y0+y1)/2+.012,ZW-.05,ZW)),None,PL_['linen'],'x','win'));P.append((BX(a-.02,b+.02,y0-.02,y1+.02,ZW-.09,ZW-.08),None,PL_['linen'],'x','tsky'))
    # height ruler, paper lanterns, wall lamp, couch with paper roll
    x=.92;P.append((BX(x-.075,x+.075,-.3,1.28,ZW,ZW+.012),None,U_['sun'],'x','ruler'));P.append((cat(*[BX(x-.075,x-.075+(.075 if i%2==0 else .042),-.25+i*.09,-.238+i*.09,ZW+.012,ZW+.016) for i in range(17)]),None,U_['plum'],'x','ticks'))
    for i,(x,y,z,r,c) in enumerate(((-.05,1.30,-.8,.085,'sun'),(.22,1.12,-.7,.065,'rasp'),(.47,1.36,-.85,.075,'teal'))):
        q=lathe([(.001,-r),(r*.5,-r*.88),(r*.86,-r*.5),(r,0),(r*.86,r*.5),(r*.5,r*.88),(.001,r)],16,None,(x,y,z));P.append((q,None,U_[c],'cloth','lan%d'%i));P.append((cyl((x,y+r,z),(x,2.4,z),.004,6),None,P2['dark'],'x','str%d'%i))
    P.append((cat(rbox(-.30,1.7,-.24,-.12,-1.12,-.62,.04,4),rbox(1.05,1.75,-.14,.04,-1.10,-.64,.05,4)),None,U_['rasp'],'gloss','couch'));P.append((BX(-.28,1.3,-.122,-.112,-1.04,-.70),None,PL_['linen'],'x','paper'));P.append((cat(*[cyl((x,-.24,z),(x,FL_,z),.020) for x in(-.2,1.2) for z in(-1.06,-.68)],BX(-.25,1.3,-.50,-.47,-1.06,-.68)),None,PC['grey'],'gloss','cleg'))
    return P
LT=[((-2.6,2.4,2.4),3.6,.30),((.2,1.5,-.3),1.5,.25)]
CR=camera(-5,7,196,(-.055,.02,0))
def ramp(v,p,d=.8):p=np.asarray(p);h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*d),0,len(p)-1).astype(int)].astype(np.uint8)
def noise(h,w,s,k):n=gaussian_filter(np.random.default_rng(k).standard_normal((h,w)),s);return n/n.std()
def city(im,sky):
    ys,xs=np.nonzero(sky)
    if not len(ys):return im
    y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];u=(yy-y0)/(y1-y0+1);a=ramp(np.clip(.10+.62*u+.05*noise(*im.shape[:2],14,3),0,.99),hx('0a0c30 141a4c 24286a 3c3a88 6a4c9a a8609a e0808a f8ac80'),.9);r=np.random.default_rng(7);x=x0-3
    while x<x1+4:
        w=r.integers(9,17);h=int(r.uniform(.25,.62)*(y1-y0));k=(xx>=x)&(xx<x+w-1)&(yy>y1-h);a[k]=(18,14,46) if r.random()<.5 else (28,22,62);q=k&((xx-x)%4==2)&((yy-y1+h)%5==3)&(r.random(k.shape)<.55);a[q]=(255,214,120);x+=w
    im[sky]=a[sky];return im
def shot(parts,cam,faces=(),aon=10,w=300,h=520,sm=1.,lid=0.,g=(1.6,1.5)):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=LT);m=c=None
    for who,kw in faces:
        nm=d['names'];d2=dict(d);man_=who=='skin';d2['names']=['skin' if man_ and n=='skin' else 'hair' if n=='hair' and man_ else 'fskin' if n==who else 'zz' for n in nm];paint(d2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='skin' if man_ else 'fskin')
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:k=d2['ovm'];m|=k;c[k]=d2['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    o=litp(d,(.50,.46,.42),(1.0,.62,.30),(.60,.54,.66),*g);im=paintbaby(o['im'],d,sm,lid);nm=np.array(d['names']+['']);p=nm[d['pid']];hk=p=='hair';hn=noise(h,w,.9,5);im=im.astype(float);im[hk]=im[hk]*np.array([.30,.26,.30])*(1+.35*hn[hk][:,None])+8;im=np.clip(im,0,255).astype(np.uint8);im=city(im,(p=='tsky'))
    return dict(im=im,m=d['m'],pal=np.isin(p,['h_skincD','m_slvD']))
def people3(k,ph=0.,lid=0.,q=False):
    """k 0: father ready to leave, doctor's hand down .. 1 palm up"""
    MP=dict(root=(.03,0,-.12),rroot=(0,-4,0),neck=(12,-14,-8),waist=(0,0,0))
    MP=base('M',**{x:v for x,v in MP.items()});BR=rot(-6,-4,0);br=np.array([.03,.245,.115])
    MP=hands_(MP,R=((-.055,.205,.330),(1.,.10,.25),(.0,.2,-1.)),L=((.075,.315,.300),(-1.,.15,.35),(.0,.0,-1.)))
    b,T=bab(br,BR,ph,1.,lid,.45)
    m,_=W('M',MP)
    FP_=dict(root=(-.47,.02,.10),rroot=(0,34,0),neck=(6,16,0),waist=(2,0,0),hipL=(-9,0,-2),knL=(9,0,0),hipR=(8,0,2),knR=(7,0,0),shR=(-14,0,9),elR=(-18,0,0),shL=(4,0,-10),elL=(-16,0,0),sc=1.02,sx=.95,twL=0.,twR=0.)
    f=man(FP_,'slate','ash','dark' and SKM);g=hpt(FP_,'R',(0,-.03,0))
    c=carrier(g+np.array([0,-.02,0]),ry=48,sc=.80)
    DP0=base('D',root=(.51,0,.06),rroot=(0,-56,0),neck=(5,4,0),waist=(1,0,0),shL=(2,0,-12),elL=(-14,0,0),shR=(2,0,12),elR=(-14,0,0),twL=-70.,twR=70.)
    DP1=hands_(dict(DP0,twL=0.,twR=0.),R=((-.17,.60,.34),(.05,1.,.05),(-.1,.05,1.)));DP=mix(DP0,DP1,k);DP['sc']=float(np.mean(DP['sc']));DP['sx']=float(np.mean(DP['sx']));DP['twL']=float(np.mean(DP['twL']));DP['twR']=float(np.mean(DP['twR']))
    dr,_=doctor({x:(tuple(v) if np.ndim(v) else float(v)) for x,v in DP.items()});return m+b+f+c+dr
Q['slate']=U_['slate'];Q['ash']=U_['ash']
if __name__=='__main__':
    A=sys.argv[1:];bg=clinic();F=(('fskinM',dict(brow=.4,o=1.)),('skin',dict(brow=.5)),('fskinD',dict(brow=.2)))
    if 't' in A:
        o=[shot(bg+people3(k),CR,F,aon=4) for k in(0.,1.)];print(time.time()-t0);cv2.imwrite(HERE+'t/room.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        o=[shot(bg+people3(k,ph,l),CR,F,aon=13,lid=l) for k,ph,l in((0,0,0),(.35,.15,0),(.72,.3,0),(1,.45,0),(1,.7,0),(1,.45,1))];pickle.dump(o,open(A_+'room.pkl','wb'));print(time.time()-t0)
