"""our boy at his school desk, front and from behind; the classroom with hands up"""
from boy import *
from PIL import Image,ImageDraw
T_='t' in sys.argv;AO=4 if T_ else 16
def W1(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def show_(L,n,bg=None,k=1.3):
    o=[]
    for q in L:
        a=np.full((520,300,3),(110,150,190),np.uint8) if bg is None else bg.copy()
        for s in (q if isinstance(q,list) else [q]):paste(a,s)
        o.append(a)
    cv2.imwrite(HERE+f't/{n}.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
ZW=-1.35;OP=-.18
def wall(ZW=ZW,x=2.6,bk=True):
    P=[(BX(-x,x,FY-.05,FY,ZW-.1,3.),None,Q['mint'],'floor','floor'),(BX(-x,x,.18,3.4,ZW-.06,ZW),None,Q['sun'],'wall','wall'),(BX(-x,x,FY,.18,ZW-.06,ZW),None,Q['plumd'],'wall','dado'),(cat(BX(-x,x,.16,.20,ZW,ZW+.03),BX(-x,x,FY,FY+.07,ZW,ZW+.02)),None,Q['white'],'x','rail')]
    if bk:
        P+=[(BX(-.95,.42,.50,1.32,ZW,ZW+.02),None,Q['leaf'],'wall','board'),(cat(BX(-1.0,.47,.45,.50,ZW,ZW+.05),BX(-1.0,.47,1.32,1.37,ZW,ZW+.04),BX(-1.0,-.95,.45,1.37,ZW,ZW+.04),BX(.42,.47,.45,1.37,ZW,ZW+.04)),None,Q['birch'],'wood','bfr')]
        P+=[(cat(BX(.62,1.5,.46,.50,ZW,ZW+.10),BX(.62,.67,.46,1.6,ZW,ZW+.05),BX(1.02,1.05,.46,1.6,ZW,ZW+.04)),None,Q['white'],'x','wfr'),(BX(.66,1.5,.50,1.6,ZW,ZW+.012),None,Q['sky'],'x','pane')]
    return P
def paintroom(d):
    nm=np.array(d['names']+[''])[d['pid']];im=d['im'].astype(float);X=d['X'];h,w=nm.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    m=nm=='pane';u=(X[...,1]-.5)/1.1;sk=hx('fff2cc ffe3a6 d8ecee a4d8f0 74c0ec');im[m]=sk[np.clip((u*5+(b-.5)).astype(int),0,4)][m];t=m&(u<.34+.08*np.sin(X[...,0]*13)+.04*np.sin(X[...,0]*41));p=hx('17603a 2a864a 58ac58 98d072');im[t]=p[np.clip((u*9+(b-.5)).astype(int),0,3)][t]
    m=nm=='board';r=vn(np.stack([X[...,0]*5,X[...,1]*9+X[...,0]*4,0*X[...,0]],-1),1.,3);k=m&(r>.30)&(b<.35);im[k]=im[k]*.75+np.array([210,230,220])*.25
    f=nm=='floor';u=X[...,0]+.5*X[...,2];k=f&(np.mod(u,1.3)<.75)&(np.mod(u,1.3)>.06);im[f]*=.72;im[k]=im[k]*1.25+np.array([26,20,6])
    im[~d['m']]=(24,16,40);return im.clip(0,255).astype(np.uint8)
CAMH=camera(-9,13,470,(-.0,.27,.16))
RD=dict(SITC,neck=(20,0,0),waist=(9,0,0));UP=dict(SITC,neck=(-10,0,0),waist=(3,0,0))
def TR(parts,dx,dz=0,ry=0):
    return [(trimesh.Trimesh(np.asarray(p[0].vertices)+[dx,0,dz],p[0].faces,process=False),p[1] if p[1] is not None else np.asarray(p[0].vertices),*p[2:]) for p in parts]
def dsk(bk=True):return desk(0,False)+(book(0,.33,w=.135,d=.095,cov='sky') if bk else [])+chair('sky')
def shelf():
    r=np.random.default_rng(8);P=[(cat(BX(-1.5,1.5,.17,.20,ZW,ZW+.24),BX(-1.5,1.5,-.13,-.10,ZW,ZW+.24),*[BX(x-.012,x+.012,FY,.2,ZW,ZW+.24) for x in(-1.0,-.34,.32,.98)]),None,Q['birch'],'wood','shelf')];B={}
    for y in(-.10,FY+.02):
        x=-1.3
        while x<1.3:
            w=r.uniform(.026,.055);h=r.uniform(.15,.24) if y>-.2 else .13;c=('red','sky','grass','must','grape','aqua','white','pink')[int(r.integers(8))]
            if min(abs(x+w/2-v) for v in(-1.0,-.34,.32,.98))>.05 and r.random()>.08:B.setdefault(c,[]).append(BX(x,x+w-.004,y,y+h,ZW+.02,ZW+.18+r.uniform(-.02,.02)))
            x+=w
    for c,m in B.items():P.append((cat(*m),None,Q[c],'cloth','bk'+c))
    gx,gy=-.36,.36;P.append((ball((gx,gy,ZW+.13),(.115,.115,.115)),None,Q['sky'],'gloss','globe'));P.append((cat(cyl((gx,.20,ZW+.13),(gx,.215,ZW+.13),.07,24),cyl((gx,.21,ZW+.13),(gx,.25,ZW+.13),.014)),None,Q['steel'],'gloss','gst'))
    # the rosette he won last year
    rx,ry=-.03,.375;th=np.linspace(0,2*np.pi,72,endpoint=False);P.append((loft([np.stack([rx+q*(1+.09*np.sin(th*12))*np.sin(th),ry+q*(1+.09*np.sin(th*12))*np.cos(th),np.full(72,z)],1) for q,z in((.078,ZW),(.078,ZW+.02),(.05,ZW+.03))]),None,Q['red'],'cloth','ros'))
    P.append((cat(*[BX(rx+a-.020,rx+a+.020,ry-.145,ry-.03,ZW,ZW+.012) for a in(-.030,.030)]),None,Q['red'],'cloth','rib'));P.append((cyl((rx,ry,ZW+.02),(rx,ry,ZW+.045),.050,40),None,Q['must'],'gloss','gold'));return P
def starg(d):
    nm=np.array(d['names']+[''])[d['pid']];X=d['X'];im=d['im'];m=nm=='gold';u,v=X[...,0]+.03,X[...,1]-.375;a=np.arctan2(u,v);r=np.hypot(u,v);k=m&(r<.037*(.50+.50*np.abs(((a/(2*np.pi)*5)%1)-.5)*2)**1.0);im[k]=(255,250,214)
    m=nm=='globe';A=(X-np.array([-.36,.36,ZW+.13]))/.115;n=vn(A,1.6,5);k=m&(n>.10);b=np.tile(B8+.5,(66,38))[:520,:300];im[k]=Q['grass'][np.clip((5.5+2.5*d['N'][...,1]-1.5*d['N'][...,0]+b).astype(int),2,9)][k];return d
def front():
    o={};o['bg']=paintroom(starg(render(wall()+shelf(),CAMH,aon=AO,aol=.3,edge=.02,line=(30,16,40))))
    def her(p,ex=None,**k):return grab(eyem(bshot(p,CAMH,dsk() if ex is None else ex,aon=AO,**k)),('ey',))
    S={'d':(RD,dict(lid=.18,gaze=(0,-.30))),'d2':(dict(RD,neck=(21.5,3,0)),dict(lid=.18,gaze=(.14,-.28))),'db':(RD,dict(lid=1.)),'u':(UP,dict(lid=OP,frown=.6)),'ub':(UP,dict(lid=1.,frown=.6)),'s':(UP,dict(lid=OP,sm=1.)),'sb':(UP,dict(lid=1.,sm=1.))}
    X_=dict(SITC,neck=(4,22,0),waist=(6,8,0),shL=(-46,0,6),shR=(-46,0,-6),elL=(-66,-78,0),elR=(-66,78,0));S['x']=(X_,dict(lid=.05,frown=1.,gaze=(.25,-.05)));S['x2']=(dict(X_,neck=(8,26,2)),dict(lid=.05,frown=1.,gaze=(.25,-.1)));S['xb']=(X_,dict(lid=1.,frown=1.))
    J0=dict(RD,neck=(6,0,0));S['j0']=(J0,dict(lid=OP,frown=.7,gaze=(.0,-.25)));S['j1']=(dict(J0,neck=(1,0,3),shL=(-52,0,-20),shR=(-48,0,16),elL=(-72,-30,0),elR=(-66,26,0)),dict(lid=OP,frown=.7,gaze=(0,-.15)));S['j2']=(dict(J0,neck=(3,0,1),shL=(-43,0,-13),shR=(-40,0,11),elL=(-60,-30,0),elR=(-58,28,0)),dict(lid=OP,frown=.7,gaze=(0,-.2)))
    for n,(p,k) in S.items():o[n]=her(p,**k)
    lashes(o['db'],o['d']);lashes(o['ub'],o['u']);lashes(o['sb'],o['s']);lashes(o['xb'],o['x']);[o[n].pop('ey',0) for n in S];o['page']=proj(CAMH,np.array([(-.13,DT+.02,.24),(.13,DT+.02,.24),(-.13,DT+.02,.42),(.13,DT+.02,.42)]))[:,:2];W1('front',o);show_([o[n] for n in('d','u','s','x','j0','j1')],'front',o['bg'])
CAMB=camera(176,60,600,(0,.20,.36))
def back():
    """over his shoulder: the page lies towards us and reads the right way up"""
    o={};B=[(rbox(-.40,.40,DT-.03,DT,.15,.72,.012,4),None,Q['birch'],'wood','desk')]+chair('sky')+[(cyl((-.27,DT+.008,.36),(-.25,DT+.008,.54),.008,8),None,Q['red'],'x','pencil')];w,d,y=.185,.155,DT+.012;ZP=.475;pg=[(BX(-w-.012,w+.012,DT,DT+.006,ZP-d-.012,ZP+d+.012),None,Q['sky'],'x','cover'),(BX(-w,w,DT+.006,y,ZP-d,ZP+d),None,Q['white'],'flatc','page')]
    P=dict(SITC,neck=(8,0,0),waist=(2,0,0),shL=(-40,0,-16),shR=(-40,0,16),elL=(-44,-6,0),elR=(-44,6,0))
    e=render([p for p in wall(bk=False) if p[4]=='floor']+B+pg,CAMB,aon=AO,aol=.2,edge=.02,line=(30,16,40));o['bg']=paintroom(e);o['pg']=np.array(e['names']+[''])[e['pid']]=='page'
    q=proj(CAMB,np.array([(w,y,ZP+d),(-w,y,ZP+d),(w,y,ZP-d),(-w,y,ZP-d)]))[:,:2];o['q']=q
    for n,p in(('a',P),('b',dict(P,neck=(9.5,4,1)))):o[n]=grab(bshot(p,CAMB,aon=AO))
    W1('back',o);print(q);show_([o['a'],o['b']],'back',o['bg'])
CAMC=camera(-7,24,150,(0,.32,-.75))
def klass():
    o={};o['bg']=paintroom(render(wall(-3.4,3.2),CAMC,aon=AO,aol=.35,edge=.03,line=(30,16,40)));r=np.random.default_rng(3);xs=(-.80,0,.80);seat=[];ids=iter([1,0,2,3,4,5,6,7,8,9,10,1])
    for z in(0,-1.0,-2.0,-2.95):
        for x in xs:seat.append((x+(.0 if z==0 else .1*(-1)**int(z)),z,next(ids)))
    o['seat']=[]
    for x,z,i in sorted(seat,key=lambda s:s[1]):
        L=[]
        for st in range(3):
            up=-1 if (i+int(z))%2 else 1;P=dict(SITC,neck=(-12,0,0),waist=(2,0,0));
            if st:P['shL' if up<0 else 'shR']=(-168+(5 if st==2 else 0),0,(-up)*(10+(7 if st==2 else 0)));P['elL' if up<0 else 'elR']=(-8,0,0);P['neck']=(-14,0,4*up)
            d=shot(TR(desk(i,True,cov=('sky','red','grass')[i%3])+chair('sky')+(child(i,P,sm=1.) if i else boy(P,sm=1.)),x,z),CAMC,i=i,f=dict(red=.3),edge=.024,aon=AO);
            if i==0 and z==0:d=paintb(d,sm=1.)
            L.append(grab(d))
        o['seat'].append((x,z,i,L))
    W1('klass',o);show_([[s[3][k] for s in o['seat']] for k in(0,1,2)],'klass',o['bg'],1.6)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
