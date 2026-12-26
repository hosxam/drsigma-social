"""the drum seen down the canal; white cells and germs; medicine bottles, oral syringe; the hospital at night"""
from earb import *
import geo
from bk2 import kit_txt,F3
sz=300
def otos(o):
    """left drum from outside: handle towards the front-top, light cone at 7 o'clock"""
    cam=camera(0,0,250,(0,0,0));o['f']=[]
    def dome(k):
        q=(k+1)/2
        def f(u,v):
            a=v*2*math.pi;x,y=u*math.sin(a),u*math.cos(a);z=lp(-.30*(1-u)**1.1,.34*(1-u**2.2)**.8+.05*q*math.sin(3*a+1)*u*(1-u)*2,q);return (x*.52,y*.55,z)
        return grid(f,60,120)
    th=np.linspace(0,2*np.pi,90,endpoint=False);can=loft([np.stack([r*np.sin(th)*(1+.02*np.sin(3*th+z*5)),r*1.05*np.cos(th),np.full(90,z)],1) for r,z in((.50,-.06),(.54,.02),(.56,.10),(.60,.3),(.68,.6),(.95,1.2))])
    for k in np.linspace(-1,1,8 if not T_ else 2):
        q=(k+1)/2;um=np.array([.01,-.02,-.27]);lpc=np.array([-.13,.40,-.03]);dz=np.array([0,0,lp(.030,-.16,q)]);mb=lambda p:np.array([p[0],p[1],lp(p[2],.25*(1-min(1,math.hypot(p[0]/.52,p[1]/.55))**2.2),q)]);h=tubm([mb(um)+dz,mb((um+lpc)/2)+dz,mb(lpc)+dz],[.022,.024,.028]);b=ball(mb(lpc)+dz,(.040,.036,.036))
        d=render([(dome(k),None,Q['drumc']*(1-q)+Q['drumr']*q,'x','dome'),(cat(h,b),None,Q['ossi'],'gloss','mal'),(can,None,Q['pinkb'],'x','canal')],cam,300,300,aon=AO,aol=.3,edge=.03,line=(40,10,30))
        nm=np.array(d['names']+[''])[d['pid']];X=d['X'];x,y=X[...,0]/.52,X[...,1]/.55;r=np.hypot(x,y);im=d['im'].astype(float);m=(nm=='dome')&~d['e'];b_=B5(300,300)+.5;a=np.arctan2(x,y)
        rr=np.random.default_rng(7);VM=np.zeros((300,300),np.uint8)
        for i in range(15):
            an=rr.uniform(0,6.28);R_=.99;p=[];tw=rr.uniform(-.5,.5);en=rr.uniform(.45,.75)-.30*q
            while R_>en:p.append((150+250*.52*R_*math.sin(an),150-250*.55*R_*math.cos(an)));R_-=.045;an+=.05*tw+rr.normal(0,.045)
            cv2.polylines(VM,[np.round(p).astype(np.int32)],False,1,1)
            if len(p)>5:
                j=len(p)//2;an2=an+rr.choice([-1,1])*.35;z=[p[j]]
                for l in range(5):z.append((z[-1][0]+(150-z[-1][0])*.09+6*math.cos(an2+l*.3),z[-1][1]+(150-z[-1][1])*.09+6*math.sin(an2+l*.3)))
                cv2.polylines(VM,[np.round(z).astype(np.int32)],False,1,1)
        ves=m&(VM>0);kk=.40+.35*q;im[ves]=im[ves]*(1-kk)+np.array([176,20,40])*kk
        w=np.exp(-((r-.98)/.05)**2)*m;im=im*(1-.5*w[...,None])+np.array([250,232,220])*.5*w[...,None]
        ca=np.abs(((a-math.radians(205)+math.pi)%(2*math.pi))-math.pi);cone=m&(ca<.20)&(r>.12)&(r<.86)&(b_<(1-q*2.2));im[cone]=im[cone]*.25+np.array([255,255,250])*.75
        sp=m&(np.hypot((x+.28)/.16,(y-.34)/.10)<1)&(b_<q*1.1);im[sp]=im[sp]*.3+np.array([255,236,224])*.7
        o['f'].append(np.where(d['m'][...,None],im,0).clip(0,255).astype(np.uint8))
def cells(o):
    """white cell (lobed nucleus shining through) and paired germs"""
    cam=camera(0,0,44,(0,0,0));o['w']=[];o['g']=[]
    for i in range(6 if not T_ else 2):
        m=trimesh.creation.icosphere(5);v=np.asarray(m.vertices);n=vn(v+i*.35,1.3,4);n2=vn(v+i*.2,4.2,7);v=v*(1+.12*n+.07*n2)[:,None];d=render([(trimesh.Trimesh(v,m.faces,process=False),None,Q['moonc'],'gloss','c')],cam,110,110,aon=AO,aol=.4,edge=.2,line=(30,24,70));X=d['X'];k=d['m']&~d['e'];im=d['im'].astype(float);L=np.zeros(k.shape)
        for a in(0,1,2):aa=.5+i*.12+a*1.9;L=np.maximum(L,1-np.hypot(X[...,0]-.38*math.cos(aa),X[...,1]-.34*math.sin(aa))/.36)
        z=k&(L>0);im[z]=im[z]*.35+np.array([112,60,170])*.62+np.clip(L[z],0,.6)[:,None]*30;gr=k&~z&(vn(X,9,3)>.62);im[gr]=im[gr]*.6+np.array([150,110,200])*.4;o['w'].append(dict(im=im.clip(0,255).astype(np.uint8),m=d['m']))
    P0=hx('10240a 1e4410 326c1a 4c9626 70bc38 98d858 c0ee86 e2fcb8 f6ffe6 ffffff ffffff')
    for i in range(8 if not T_ else 3):
        a=i*math.pi/8;c=np.array([math.cos(a),math.sin(a),0]);pr=cat(*[tubm([c*s*.06+c*s*.10,c*s*.24,c*s*.42],[.23,.24,.17]) for s in(1,-1)]);d=render([(pr,None,P0,'gloss','g')],camera(0,0,22,(0,0,0)),30,30,aon=AO,aol=.4,edge=.2,line=(8,30,10));o['g'].append(dict(im=d['im'],m=d['m']))
def meds(o):
    th=np.linspace(0,2*np.pi,64,endpoint=False);rv=lambda pr:loft([np.stack([r*np.sin(th),np.full(64,y),r*np.cos(th)],1) for r,y in pr]);cam=camera(0,10,250,(0,.02,0))
    for n,p,a,b,col in(('para','coral','PARACE-','TAMOL',(150,30,30)),('ibu','must','IBU-','PROFEN',(130,70,0))):
        R=.215;B=rv([(.001,-.42),(.20,-.42),(R,-.40),(R,.20),(.19,.27),(.10,.33),(.095,.38)]);C=rv([(.12,.36),(.125,.37),(.125,.50),(.11,.515),(.001,.515)]);L=rv([(R+.004,y) for y in np.linspace(-.34,.14,10)]);d=render([(B,None,Q[p],'gloss','b'),(C,None,Q['white'],'gloss','c'),(L,None,Q['cream'],'x','l')],cam,130,250,aon=AO,aol=.2,edge=.02);nm=np.array(d['names']+[''])[d['pid']];im=d['im'];ar=np.zeros((250,130,3),np.uint8);kit_txt(ar,(66,130),a,(255,)*3);kit_txt(ar,(66,158),b,(255,)*3);t=(ar[...,0]>127)&(nm=='l');im[t]=col;A=d['X'];z=(nm=='l')&((np.abs(A[...,1]-.115)<.012)|(np.abs(A[...,1]+.315)<.012));im[z]=Q[p][5]
        kk=(nm=='c')&(((np.arctan2(A[...,0],A[...,2])*9)%1)<.35)&(A[...,1]<.5);im[kk]=(im[kk]*.8).astype(np.uint8);o[n]=dict(im=im,m=d['m'])
def prism(p,c,h):
    p=np.array(p,float);n=len(p);V=np.concatenate([np.c_[p,np.zeros(n)],np.c_[p,np.full(n,h)],[[*c,0],[*c,h]]]);F=[]
    for i in range(n):j=(i+1)%n;F+=[[i,j,2*n],[n+i,n+j,2*n+1],[i,j,n+i],[j,n+j,n+i]]
    return flat(trimesh.Trimesh(V,np.array(F),process=False))
def hosp(o):
    P=[(BX(-3,3,-1.3,-1.0,-3,3),None,Q['ink'],'wall','road'),(BX(-1.15,1.15,-1.,.95,-1.6,-.9),None,Q['aqua'],'wall','bld'),(BX(-1.95,-1.15,-1.,.25,-1.6,-1.1),None,Q['teal'],'wall','bld2'),(BX(1.15,1.95,-1.,.45,-1.6,-1.1),None,Q['teal'],'wall','bld2')]
    P+=[(cat(BX(-.72,.72,-.36,-.24,-.9,-.30),BX(-.70,-.62,-1.,-.36,-.42,-.34),BX(.62,.70,-1.,-.36,-.42,-.34)),None,Q['red'],'gloss','can'),(BX(-.42,.42,-1.,-.40,-.92,-.885),None,Q['moon'],'flatc','door'),(cat(BX(-.02,.02,-1.,-.40,-.89,-.87),BX(-.46,-.42,-1.,-.38,-.90,-.86),BX(.42,.46,-1.,-.38,-.90,-.86)),None,Q['steel'],'gloss','dfr')]
    w=[BX(x-.10,x+.10,y-.09,y+.09,-.9,-.885) for y in(-.02,.34) for x in(-.9,-.55,-.2,.2,.55,.9)]+[BX(x-.10,x+.10,y-.09,y+.09,-1.1,-1.085) for y in(-.70,-.35,.0) for x in(-1.72,-1.38,1.38,1.72)];P.append((cat(*w[::2]),None,Q['moon'],'flatc','win1'));P.append((cat(*w[1::2]),None,Q['navy'],'gloss','win2'))
    P.append((BX(-.30,.30,.62,1.22,-.95,-.84),None,Q['white'],'gloss','sign'));P.append((cat(BX(-.18,-.09,.71,1.13,-.84,-.82),BX(.09,.18,.71,1.13,-.84,-.82),BX(-.10,.10,.88,.96,-.84,-.82)),None,Q['red'],'x','H'))
    cam=camera(0,9,128,(0,.12,0));d=render(P,cam,300,520,aon=AO,aol=.5,edge=.03,line=(10,8,30));nm=np.array(d['names']+[''])[d['pid']];X=d['X'];im=d['im']*np.array([.60,.66,1.0]);lit=np.isin(nm,['door','win1']);im[lit]=d['im'][lit]*np.array([1.05,.95,.72]);k=np.isin(nm,['sign','H','can']);im[k]=d['im'][k]*np.array([1.02,.92,.95]);g=np.clip(1-np.hypot(X[...,0]/1.0,(X[...,2]+.2)/1.3),0,1)*(nm=='road');g=np.floor(g*6+B5(520,300)+.5)/6;im+=g[...,None]*np.array([150,110,40]);ln=(nm=='road')&(np.abs(X[...,2]-1.35)<.05)&((X[...,0]%.7)<.42);im[ln]=(190,190,210)
    Y,XX=np.mgrid[0:520,0:300];sky=hx('0a0c2c 12164a 1c2468 2c3688 4450a4');s=sky[np.clip((Y/330*4+B5(520,300)+.5).astype(int),0,4)];im=np.where(d['m'][...,None],im,s);r=np.random.default_rng(3)
    for i in range(60):
        a,b=r.integers(0,300),r.integers(0,230)
        if not d['m'][b,a]:im[b,a]=(230,236,255)
    o['h']=im.clip(0,255).astype(np.uint8)
    # family car from the side
    prof=[(-.62,-.10),(-.62,.06),(-.52,.12),(-.34,.14),(-.20,.33),(.18,.33),(.34,.15),(.58,.10),(.62,.02),(.62,-.10)];pm=prism(prof,(0,.02),.46);P=[(pm,None,Q['quilt'],'gloss','car')];gw=[]
    for p in([(-.29,.155),(-.18,.295),(-.02,.295),(-.02,.155)],[(.02,.155),(.02,.295),(.16,.295),(.28,.155)]):gw.append(prism(p,np.mean(p,0),.47))
    P.append((cat(*gw),None,Q['moon'],'flatc','gl'));P.append((cat(*[cyl((x,-.11,-.01),(x,-.11,.49),.115,30) for x in(-.36,.36)]),None,Q['ink'],'x','ty'));P.append((cat(*[cyl((x,-.11,.48),(x,-.11,.50),.06,24) for x in(-.36,.36)]),None,Q['steel'],'gloss','hub'));P.append((ball((.60,.03,.42),(.03,.035,.05)),None,Q['moon'],'flatc','hl'))
    d=render(P,camera(0,10,96,(0,.05,.23)),140,90,aon=AO,aol=.2,edge=.03,line=(12,6,22));o['car']=dict(im=d['im'],m=d['m'])
Q['moonc']=hx('2a2450 4a4280 6e68ac 948fcc b8b4e4 d4d2f2 e8e8fa f6f6ff ffffff ffffff ffffff')
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n=='t':continue
        o={};globals()[n](o);print(n,round(time.time()-t0),flush=True)
        if T_:
            L=[]
            for v in o.values():
                for q in (v if isinstance(v,list) else [v]):L.append((q['im'],q['m']) if isinstance(q,dict) else (q,None))
            geo.show(L,HERE+f't/{n}.png',2)
        else:W1('x_'+n,o)
