from cls import *
import place as PL
def grab(d,keep=('im','m','k','pl','o')):q=pk(d);return {k:q[k] for k in keep}
def raw(d):return d['im'],d['m']
MCAM=camera(5,15,232,(.02,.20,.12))
RD=dict(SITC,neck=(12,0,0),waist=(9,0,0));UP=dict(SITC,neck=(-14,0,0),waist=(3,0,0))
def mid(MCAM=MCAM,out='mid',nb=True):
    o={};r=np.random.default_rng(8);P=[(BX(-1.5,1.5,FY-.05,FY,-1.2,2.6),None,Q['ink'],'floor','floor'),(BX(-1.5,1.5,FY,1.6,-1.16,-1.12),None,Q['navy'],'wall','wall')]
    sh=[BX(-1.5,1.5,y-.022,y,-1.12,-.86) for y in(-.02,.33,.68,1.03)]+[BX(x-.014,x+.014,FY,1.4,-1.12,-.86) for x in(-1.3,-.42,.46,1.30)];P.append((cat(*sh),None,Q['birch'],'wood','shelf'));B={}
    for y in(FY+.01,-.02,.33,.68):
        x=-1.28
        while x<1.28:
            w=r.uniform(.028,.062);h=r.uniform(.19,.29);c=('red','sky','grass','must','grape','aqua','white','pink')[int(r.integers(8))]
            if min(abs(x+w/2-v) for v in(-1.3,-.42,.46,1.3))>.05 and r.random()>.06:B.setdefault(c,[]).append(BX(x,x+w-.004,y,y+h,-1.08,-.89+r.uniform(-.02,.02)))
            x+=w
    for c,m in B.items():P.append((cat(*m),None,Q[c],'cloth','bk'+c))
    d=render(P,MCAM,aon=18,aol=.25,edge=.02,line=(8,6,20));a=d['im'].astype(float);a[~d['m']]=(8,8,22);o['bg']=(a*np.array([.56,.56,.70])).astype(np.uint8)
    for n,dx,i in((('L',-.75,2),('R',.75,5)) if nb else ()):
        T=lambda parts:[(trimesh.Trimesh(np.asarray(p[0].vertices)+[dx,0,0],p[0].faces,process=False),p[1] if p[1] is not None else np.asarray(p[0].vertices),*p[2:]) for p in parts]
        for s,pz,l in(('d',RD,0.),('f',dict(UP,neck=(-10,18*(1 if dx>0 else -1)*-1,0)),0.)):
            d=shot(T(desk(i)+chair()+child(i,pz,sm=.8)),MCAM,i=i,f=dict(red=.3),edge=.02);o[n+s]=grab(plaster(d))
    def her(p,l=0.,g=(0,0),turn=None):return grab(shot(desk(0,False)+book(0,.33,w=.135,d=.095,turn=turn)+chair()+child(0,p,lid=l,sm=.7),MCAM,i=0,f=dict(lid=l,gaze=g,red=.4),edge=.02,aon=18))
    o['d']=her(RD,.22,(0,-.25));o['d2']=her(dict(RD,neck=(13.5,3,0)),.22,(.12,-.25));o['db']=her(RD,1.);o['u']=her(UP,0.,(0,0));o['ub']=her(UP,1.)
    for j,k in enumerate((.12,.3,.5,.7,.88)):
        e=math.sin(math.pi*k);o['t%d'%j]=her(dict(RD,shL=(-34-10*e,0,-8-6*e),elL=(-50-16*e,-30-22*k,0)),.22,(.2-.4*k,-.25),k)
    pickle.dump(o,open(A_+out+'.pkl','wb'));print('mid',time.time()-t0,flush=True)
MCAM2=camera(5,13,345,(.0,.27,.12))
def mid2():mid(MCAM2,'mid2',False)
def facec():
    P=dict(SITC,neck=(4,0,0),waist=(0,0,0));c=tow(P,np.array([[0,7.05,.6]]))[0];cam=camera(-6,2,1080,tuple(c+np.array([0,-.012,0])));o={}
    Lh=np.array([-.25,-.10,.96]);Lh/=np.linalg.norm(Lh)
    for n,l,g in(('f',0.,(0,0)),('b',1.,(0,0)),('h',.0,(-.16,-.05)),('d',.25,(0,-.28))):
        d=shot(child(0,P,lid=l,sm=.6),cam,i=0,f=dict(lid=l,gaze=g,red=.4),edge=.008,aon=20);q=grab(d);x,y=q['o'];h,w=q['m'].shape;N=d['N'][y:y+h,x:x+w];ey=np.isin(np.array(d['names']+[''])[d['pid']],['k_eye'])[y:y+h,x:x+w]
        if n=='f':EY=(ey,q['o'])
        if l>.8:
            e0,oo=EY
            for X_e in np.flatnonzero(e0.any(0)):
                yy=np.flatnonzero(e0[:,X_e]);X2=X_e+oo[0]-q['o'][0];Y2=int(round(yy.min()*.25+yy.max()*.75))+oo[1]-q['o'][1];q['im'][Y2:Y2+2,X2]=(52,18,20);q['im'][Y2+2,X2]=(150,82,64)
        q['hot']=np.floor(np.clip((N@Lh)*1.25-.25,0,1)*6+np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]).astype(np.uint8);o[n]=q
    pickle.dump(o,open(A_+'face.pkl','wb'));print('face',time.time()-t0,flush=True)
def busts():
    o=[];
    for i in range(10):
        P=dict(SITC,neck=(-2,0,0),waist=(0,0,0));c=tow(P,np.array([[0,6.75,.2]]))[0]
        for l in(0.,1.):
            d=shot(child(i,P,lid=l,sm=.8),camera(0,3,94,tuple(c+np.array([0,-.032,0]))),w=22,h=25,i=i,f=dict(lid=l,red=.2),aon=12);o.append((d['im'],d['m']))
    pickle.dump(o,open(A_+'bust.pkl','wb'));print('bust',time.time()-t0,flush=True)
def vial():
    th=np.linspace(0,2*np.pi,60,endpoint=False);L=lambda pr:loft([np.stack([r*np.sin(th),np.full(60,y),r*np.cos(th)],1) for r,y in pr])
    glass=L([(.001,-1.),(.50,-1.),(.56,-.94),(.56,.45),(.52,.60),(.30,.72),(.27,.78),(.27,.95),(.36,.97),(.36,1.05)]);lab=L([(.568,-.72),(.572,-.72),(.572,.30),(.568,.30)]);cap=L([(.38,1.0),(.40,1.02),(.40,1.24),(.37,1.28),(.20,1.28)]);st_=L([(.20,1.27),(.20,1.30),(.001,1.30)])
    P=[(glass,None,Q['sky'],'gloss','glass'),(lab,None,Q['cream'],'x','lab'),(cap,None,Q['steel'],'gloss','cap'),(st_,None,Q['red'],'x','st')]
    d=render(P,camera(0,10,126,(0,.14,0)),220,330,aon=20,aol=.8,edge=.05);im=d['im'];nm=np.array(d['names']+['']);X=d['X'];m=nm[d['pid']]=='glass';lq=m&(X[...,1]<.40);p=hx('5a1a3c 8a2c58 b84878 da6e98 f0a0bc fcd4e0');v=np.clip(.25+.6*np.clip(d['N']@LK,0,1)+.1*(np.abs(X[...,1]-.38)<.02),0,.99);b=np.tile(B8+.5,(330//8+1,220//8+1))[:330,:220];im[lq]=p[(np.clip(v*6+(b-.5)*.8,0,5)).astype(int)][lq];hl=m&(np.abs(X[...,0]+.40)<.03)&(X[...,1]>-.9)&(X[...,1]<.5);im[hl]=(240,250,255)
    I=Image.fromarray(im);D=ImageDraw.Draw(I);F=lambda n:ImageFont.truetype('/home/claude/px/vt.ttf',n)
    ys,xs=np.nonzero(nm[d['pid']]=='lab');cx=(xs.min()+xs.max())//2;cy=(ys.min()+ys.max())//2;D.fontmode='1';D.text((cx,cy-15),'LIVE',font=F(48),fill=(178,24,50),anchor='mm');D.text((cx,cy+22),'VACCINE',font=F(32),fill=(30,34,60),anchor='mm');D.rectangle((cx-50,cy+40,cx+50,cy+43),fill=(178,24,50));d['im']=np.array(I)
    ys,xs=np.nonzero(d['m']);z=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));pickle.dump(dict(im=d['im'][z],m=d['m'][z]),open(A_+'vial.pkl','wb'));print('vial',time.time()-t0,flush=True)
def shb(P):
    m=cat(*[ball((q*.172,.548,-.028),(.062,.066,.066)) for q in(-1,1)]);v=np.asarray(m.vertices);P=dict(dict(sc=.95,sx=.86),**P);return (trimesh.Trimesh(poser(P)(v,'m_slv'),m.faces,process=False),v,Q['coat'],'cloth','m_slv')
def doc():
    cam=camera(-8,8,226,(-.10,.10,-.3));o={};e=render(PL.exam()+PL.edoor(0),cam,aon=16,aol=.25,line=(10,6,20));a=e['im'].astype(float);a[~e['m']]=(8,8,22);PL.poster(a,cam,-1.12,-.50,.55,1.15,PL.ZB+.021,PL.art_height()) if 0 else None;o['bg']=(a*np.array([.80,.82,.94])).clip(0,255).astype(np.uint8);o['cam']=[tuple(map(float,PL.proj(cam,np.array(p))[:2])) for p in((-.81,.85,PL.ZB+.03),)]
    G=dict(SITC,root=(-.50,-.30+.045,-.40),rroot=(0,26,0),neck=(-8,8,0));W0=dict(root=(.16,-.05,-.40),rroot=(0,-36,0),waist=(12,0,0),neck=(8,-6,0),shL=(-16,0,-6),shR=(-24,0,10),elL=(-62,-34,0),elR=(-52,6,0),twL=60,twR=-60)
    for n,dn,l in(('a',0,0.),('b',1.6,0.),('c',.8,1.)):
        W_=dict(W0,neck=(8+dn*2,0,0),shR=(-24-3*dn,0,10));d=render(PL.woman(W_)+[shb(W_)],cam,aon=18,aol=.25,line=(20,6,16));d=PL.coat(d);d=mface(d,.85,.25,(-.3,-.15));o['w'+n]=grab(dict(d,names=d['names']),('im','m','o'))
        g=shot(child(0,dict(G,neck=(-8+dn,8,0)),lid=l,sm=.8),cam,i=0,f=dict(lid=l,gaze=(.1,.08),red=.4),edge=.02,aon=18);o['g'+n]=grab(g,('im','m','o'))
    pickle.dump(o,open(A_+'doc.pkl','wb'));print('doc',time.time()-t0,flush=True)
if __name__=='__main__':
    from PIL import ImageFont,Image,ImageDraw
    for k in(sys.argv[1:] or('mid','mid2','facec','busts','vial','doc')):globals()[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
    def cp(bg,*qs):
        im=bg.copy()
        for q in qs:x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']]
        return im
    g=np.full((520,300,3),(24,28,60),np.uint8);M=L('mid');F=L('face');D=L('doc');v=L('vial');vi=g.copy();h,w=v['m'].shape;vi[100:100+h,40:40+w][v['m']]=v['im'][v['m']]
    M2=L('mid2');B=L('bust');bu=g.copy()
    for i,(a,m) in enumerate(B):y=10+(i//8)*60;x=5+(i%8)*36;z=np.full((25,22,3),60,np.uint8);z[m]=a[m];bu[y:y+25,x:x+22]=z
    o=[cp(M['bg'],M['Ld'],M['Rd'],M['d']),cp(M['bg'],M['Lf'],M['Rf'],M['u']),cp(M2['bg'],M2['t2']),cp(M2['bg'],M2['u']),cp(g,F['h']),cp(D['bg'],D['wa'],D['ga']),vi,bu];cv2.imwrite(A_+'../ref/m.png',np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)])[...,::-1])
