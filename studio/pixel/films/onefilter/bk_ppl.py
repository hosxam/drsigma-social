"""the man (45) on the edge of his bed at night, seen through to the ribs; the bed from above; the car; his photo at 19"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
import bk_ppl as B;from bk_ppl import *
OF='/home/claude/px/vid/onefilter/';Q='q' in sys.argv;N=3 if Q else 11;A=sys.argv[1:]
MS=pickle.load(open(OF+'a/mesh.pkl','rb'))
YOUNG=P2['hair'].copy();P2['hair']=hx('24222a 1e1c22 28252c 332f37 3e3a43 4a464f 57525c 3c3842 75707a 88838c');GREY=hx('0c0a0e 16131a 221e28 322d38 454049 5a555e 726c74 8e888e aca6aa cac6c8 eceaea')
E_.update(wall=hx('0a1420 101e2c 182c3c 223c4c 2e4e5e 3e6270 527a84 6e949a 90b0b0 b8ceca e2ece6'),moss=hx('0a1810 12281a 1c3c26 285234 366a44 488456 609c6a 80b484 a6cca4 cce2c8 f0f8ec'),rust=hx('260a0c 421216 621c1e 84282a a63a34 c45244 da7058 ea9478 f4b89c fcdac6 fff2e8'),wt=hx('343a4c 4c546a 687288 868fa2 a2aab8 bac2cc d0d6dc e2e6e8 f0f2f2 fafafa ffffff'),
 slate=hx('10202c 18303e 244454 325a6c 447284 588a9a 70a0ae 8cb6c2 accdd6 cee4e8 eef8fa'),blue=hx('081230 0e1e48 162e66 224286 305aa4 4676be 6494d2 8ab2e2 b2d0f0 d8e8fa f8fcff'),red=hx('2a060c 4c0c14 74141c 9c1e24 c23030 dc4c42 ee7060 f89a86 fcc2b0 fee4da ffffff'))
SPLP=hx('12041c 2c0a34 4a1450 6c2068 8e3080 ae4894 c868a6 de8cba eeb2d0 f8d6e6 fff4fa');LIV=hx('16060a 2c0c10 481418 641e20 802c2a 9a3e36 b05548 c4705e d69080 e8b8a8 f8e4da')
_g=B.guy
def man(P,sh='slate',tr='dark',old=True,legs=True):
    R=_g(P,sh,tr,legs);return [(q[0],q[1],(GREY if old else YOUNG) if q[4] in('hair','brow') else q[2],q[3],q[4]) for q in R]
def inner(P,what=('bone','cart','liver','spleen')):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);f=poser(P);pal=dict(bone=PC['bone'] if 'bone' in PC else hx('2a2018 463828 685640 8a765a aa9676 c4b294 d8cab0 e8dec8 f4eede fcfaf2 ffffff'),cart=hx('24303c 3a4a58 566a78 748a96 92a8b0 aec0c6 c6d4d6 dae4e4 eaf0f0 f6fafa ffffff'),liver=LIV,spleen=SPLP)
    return [(trimesh.Trimesh(f(MS[k][0],'b_tee'),MS[k][1],process=False),None,pal[k],'gloss' if k in('liver','spleen') else 'x',k) for k in what]
def xr(P,cam,aon,w=300,what=(('bone','cart'),('spleen',),('liver',))):
    o={}
    for k in what:d=render(inner(P,k),cam,w=w,h=520,aon=aon,aol=.05,edge=.012);o[k[0]]=dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float32))
    return o
def dump(n,o):pickle.dump(o,open(OF+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
def shd(o,n=.86,w=.55):return u8_(o['n'].astype(float)*n+o['w']*w)
def sav(L,f,k=1.5):cv2.imwrite(OF+'t/'+f,cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def xshow(o,x):
    a=shd(o)//2 if 'n' in o else o['im']//2;b=x['bone'];s=x['spleen'];a[x['liver']['m']]=x['liver']['im'][x['liver']['m']];a[s['m']]=(255,80,200);k=b['m']&~(s['m']&(s['z']>b['z']));a[k]=b['im'][k];return a
# ---------------------------------------------------------------- bedroom, seen from the side of the bed
XW=1.30
def room2(bed=True):
    P=[p for p in nroom() if p[4] in('floor','matt','hbd','frame','pill','ntab','knob','lbase','shade','rug')];col=dict(hbd='moss',rug='moss',lbase='rust',frame='wood');P=[(q[0],q[1],E_[col[q[4]]] if q[4] in col else q[2],q[3],q[4]) for q in P]
    a,b,y0,y1=.10,.72,.62,1.50;X=XW
    wx=lambda x0,x1,yy0,yy1,z0,z1:BX(X+x0,X+x1,yy0,yy1,z0,z1)
    P.append((cat(wx(0,.06,FL_,3,-3,a),wx(0,.06,FL_,3,b,3),wx(0,.06,FL_,y0,a,b),wx(0,.06,y1,3,a,b)),None,E_['wall'],'wall','wall'));P.append((BX(-3,X,FL_,3,Z_-.06,Z_),None,E_['wall'],'wall','wall2'))
    P.append((cat(wx(-.03,.05,y0-.05,y1+.05,a-.05,a),wx(-.03,.05,y0-.05,y1+.05,b,b+.05),wx(-.03,.05,y1,y1+.05,a-.05,b+.05),wx(-.08,.05,y0-.06,y0,a-.09,b+.09),wx(.01,.05,y0,y1,(a+b)/2-.014,(a+b)/2+.014),wx(.01,.05,1.04,1.065,a,b)),None,E_['wt'],'x','win'));P.append((wx(.07,.08,y0,y1,a,b),None,E_['dark'],'x','tsky'))
    cur=lambda q,r:grid(lambda u,v:(X-.075+.028*np.sin(u*34)+.012*np.sin(u*14+v*3),lp(-.55,1.62,v),lp(q,r,u)+.012*np.sin(v*7+u*20)),110,20);P.append((cat(cur(a-.30,a+.05),cur(b-.05,b+.30)),None,E_['rust'],'cloth','cur'));P.append((cyl((X-.08,1.64,a-.36),(X-.08,1.64,b+.36),.016),None,E_['brass'],'gloss','rail'))
    P.append((cat(wx(-.02,0,.86,1.22,-.66,-.30)),None,E_['wood'],'x','frm'));P.append((wx(-.026,-.02,.89,1.19,-.63,-.33),None,E_['moss'],'x','pic'))
    if bed:P.append((grid(lambda u,v:(lp(-W_-.05,DX+W_,u),MT+.035+.012*np.sin(u*30+v*8)+.010*np.sin(v*33+u*6)-(.30*max(0,.05-u)/.05*1),lp(-.50,1.06,v)),110,110),None,E_['blue'],'cloth','blk'))
    return P
CS=camera(74,8,300,(-.5,.26,-.50));SW=400;PLR=[((-1.0,.46,-.60),1.2,.30),((-1.2,1.6,1.4),2.2,.30),((-1.9,1.6,.2),2.4,.35)]
def seat(**k):return dict(dict(root=(-.36,.0,-.22),rroot=(0,-90,0),hipL=(-84,0,4),hipR=(-84,0,-4),knL=(80,0,0),knR=(80,0,0),waist=(6,0,0),neck=(4,0,0),shL=(-24,0,-10),shR=(-24,0,10),elL=(-52,0,0),elR=(-52,0,0),sc=1.,sx=.92,twL=0.,twR=0.),**k)
if __name__=='__main__':
    LAMP=np.array([-.86,.03,-.84])
    if 'sit' in A:
        bg=room2();o=[];R=hold2(seat(waist=(4,0,-7),neck=(8,18,0)),LAMP+[0,.0,.09],'R',(0,-.1,-1.),(-.3,-.8,0));f1=dict(o=.8,brow=.8,bd=True)
        R=hold2(R,np.array([-.72,.09,-.10]),'L',(-1.,-.15,.0),(0,-1.,0));T_=seat(waist=(2,0,0),neck=(-4,0,0));T_=hold2(T_,poser(T_)(np.array([[-.02,.705,.165]]),'h_skinc')[0],'R',(.1,.8,.6),(1.,0,0));gp=poser(T_)(np.array([[.14,.36,.26]]),'b_tee')[0];T_=hold2(T_,gp+[.0,0,.045],'L',(-.5,.2,-.8),(0,0,-1.))
        gl=[(lathe([(.001,-.055),(.030,-.055),(.036,.055),(.032,.055),(.027,-.045),(.001,-.045)],30,None,tuple(gp)),None,E_['wt'],'gloss','glass'),(lathe([(.001,-.04),(.031,-.04),(.0345,.025),(.001,.026)],30,None,tuple(gp)),None,E_['blue'],'gloss','water')]
        H=hold2(seat(waist=(20,0,0),neck=(16,0,0)),poser(seat(waist=(20,0,0)))(np.array([[.13,.47,.13]]),'b_tee')[0],'R',(.0,.3,1.),(1.,0,0));H=hold2(H,poser(seat(waist=(20,0,0)))(np.array([[-.13,.42,.14]]),'b_tee')[0],'L',(.0,.3,-1.),(1.,0,0))
        K=[(R,f1),(dict(R,shR=tuple(np.array(R['shR'])+[5,0,3]),neck=(10,16,1)),dict(f1,o=.7)),(H,dict(o=.55,brow=1.2,bd=True)),(dict(H,waist=(22,0,1),neck=(18,0,1)),dict(o=.3,brow=1.2,bd=True)),(T_,dict(o=.8,brow=.4,bd=True,mouth=.3))]
        if Q:K=[K[0],K[4]]
        for P,f in K:
            r=shotn(bg+man(P)+(gl if P is T_ else []),CS,(('skin',f),),N,(LAMP,(-.88,.36,-.91)),L_=layn,pls=PLR,w_=SW);r['x']=xr(P,CS,N,SW) if len(o)==0 else None;o.append(r);print('sit',time.time()-t0,flush=True)
        sav([shd(r) for r in o]+[o[0]['n'],xshow(o[0],o[0]['x'])],'sit.png');Q or dump('sit',o)
    if 'top' in A:                                             # straight down on the bed
        CT=camera(0,66,330,(.02,.1,-.42));bg=[p for p in nroom() if p[4] in('floor','matt','hbd','frame','pill','ntab','knob','lbase','shade','rug')];col=dict(hbd='moss',rug='moss',lbase='rust');bg=[(q[0],q[1],E_[col[q[4]]] if q[4] in col else q[2],q[3],q[4]) for q in bg];o=[]
        HI=dict(HIM,neck=(14,-14,4));h=man(HI,legs=2);ren=lambda L:[q[:4]+('tee',) if q[4]=='hslv' else q for q in L];bl=blanket(ren(man(HI)),'blue',-.52,2.,hem='wt',cap=.40);f_=blanket(man(dict(HIM,root=(0,-.30,0))),'blue',-.34,1.,hem='wt',cap=.02)
        for p,f in((h+bl,dict(o=.05,bd=True)),(h+bl,dict(o=.55,brow=1.2,bd=True)),(f_,None))[0 if not Q else 1:]:
            if f:o.append(shotn(bg+p,CT,(('skin',f),),N,((-.88,.36,-.91),),pls=PLN))
            else:o.append(layn(render(bg+p,CT,w=300,h=520,aon=N,aol=.3,edge=.02,pls=PLN),CT))
        sav([shd(r) for r in o],'top.png');Q or dump('top',o)
    if 'orb' in A:                                             # slow walk round his left side
        o=[];P=dict(root=(0,0,0),waist=(0,0,0),neck=(0,0,0),shL=(34,0,22),shR=(0,0,-6),elL=(-6,0,0),elR=(-12,0,0),sc=1.,sx=.92,twL=0.,twR=0.);f=poser(P);ys=np.linspace(.375,.17,24)
        for y_ in((0,-46) if Q else np.linspace(6,-52,12)):
            C=camera(y_,2,640,(.035,.40,0));d=render(man(P),C,w=300,h=520,aon=N,aol=.12,edge=.02);x=xr(P,C,N);fr=f(np.stack([0*ys,ys,0*ys+.16],1),'b_tee');o.append(dict(im=d['im'],m=d['m'],x=x,scar=proj(C,fr)[:,:2]));print('orb',time.time()-t0,flush=True)
        sav([xshow(r,r['x']) for r in (o if Q else o[::4]+o[-1:])]+[o[0]['im']],'orb.png');Q or dump('orb',o)
    if 'pic' in A:
        C=camera(-10,2,760,(0,.735,0));P=dict(root=(0,0,0),neck=(-2,-6,3),shL=(0,0,-6),shR=(0,0,6));d=render(man(P,'moss','blue',False),C,w=260,h=320,aon=N,aol=.1,edge=.02);paint(d,o=1.,bd=False,smile=.9,brow=0,who='skin');a=pal_(d,d['v']);a[d['e']]=(20,8,16);a=u8_(a);dump('pic',dict(im=a,m=d['m']));sav([a],'pic.png')
    if 'car' in A:
        CC=camera(0,9,214,(0,.28,0));o=[];W0=hx('0c1018 161c28 222a38 323c4c 465262 5e6a7a 7a8694 98a4b0 b8c2ca d8dee2 f8fafa')
        MP=dict(root=(-.36,.0,-.05),hipL=(-80,0,4),hipR=(-80,0,-4),knL=(70,0,0),knR=(70,0,0),waist=(-6,0,3),neck=(10,-14,9),shL=(-10,0,-8),shR=(-10,0,8),elL=(-44,0,0),elR=(-44,0,0),sc=1.,sx=.92,twL=0.,twR=0.)
        MP=hold2(MP,np.array([-.40,.23,.20]),'L',(-1.,.0,.0),(0,0,-1.));MP=hold2(MP,np.array([-.33,.27,.20]),'R',(1.,.0,.0),(0,0,-1.))
        WP_=dict(MP,shL=(-20,0,-10),shR=(-20,0,10),elL=(-50,20,0),elR=(-50,-20,0),twL=0.,twR=0.,root=(.37,.0,-.02),waist=(2,0,0),neck=(0,4,0),sc=.97,sx=.86);wc=np.array([.37,.24,.42])
        WP_=hold2(WP_,wc+[.15,.04,-.01],'L',(-.35,1.,.3),(-.3,0,-1.));WP_=hold2(WP_,wc+[-.15,.04,-.01],'R',(.35,1.,.3),(.3,0,-1.))
        th=np.linspace(0,2*np.pi,40);tl=rot(-28,0,0);rg=[wc+tl@np.array([.17*math.cos(a),.17*math.sin(a),0]) for a in th];wh=cat(*[cyl(a,b,.014,8) for a,b in zip(rg,rg[1:])],*[cyl(wc,wc+tl@np.array([.16*math.cos(a),.16*math.sin(a),0]),.016,8) for a in(.1,3.04,-1.57)],ball(wc,(.05,.05,.03)))
        def seat_(x):return cat(rbox(x-.25,x+.25,-.15,.58,-.24,-.12,.05,4),rbox(x-.13,x+.13,.62,.86,-.22,-.13,.04,4))
        Bp=[(cat(seat_(-.36),seat_(.37)),None,W0,'cloth','seat'),(wh,None,E_['dark'],'gloss','wheel'),(rbox(-.90,.90,-.12,.19,.50,.72,.05,4),None,W0,'x','dash')]
        # shell: roof edge, pillars, bonnet, mirror
        pl=lambda a,b,r:cyl(a,b,r,14);SH=[(cat(pl((-.70,.98,.10),(-.92,.14,.80),.035),pl((.70,.98,.10),(.92,.14,.80),.035),pl((-.70,.98,.10),(.70,.98,.10),.045),rbox(-.95,.95,.98,1.03,-.8,.10,.03,3)),None,E_['rust'],'gloss','frame'),
          (grid(lambda u,v:(lp(-.95,.95,u)*(1+.03*v),.13-.20*v**2+.035*math.cos((u-.5)*3.0),lp(.78,1.5,v)),60,30),None,E_['rust'],'gloss','hood'),(rbox(-.95,.95,-.75,-.06,1.45,1.55,.06,4),None,E_['rust'],'gloss','nose'),(rbox(-.40,.40,-.36,-.20,1.53,1.58,.02,3),None,E_['dark'],'x','gril'),(cat(*[ball((s*.70,-.24,1.54),(.16,.075,.05)) for s in(-1,1)]),None,E_['wt'],'gloss','lamp'),(rbox(-.10,.10,.86,.92,.06,.09,.02,3),None,E_['dark'],'gloss','mir'),(cat(*[rbox(s*1.04-.09,s*1.04+.09,.12,.26,.62,.70,.03,3) for s in(-1,1)]),None,E_['rust'],'gloss','smir')]
        for f,g in(((dict(o=.45,brow=1.1,bd=True),dict(o=1.,brow=.6)),(dict(o=.06,brow=1.1,bd=True),dict(o=1.,brow=.6,gaze=-.4)))[:1 if Q else 2]):
            d=shotn(Bp+SH+man(MP)+[q for q in B.lady(WP_,'nav','moss')],CC,(('skin',f),('fskin',g)),N,((-.70,-.24,1.54),(.70,-.24,1.54)),pls=[((-.5,1.0,1.2),1.8,.3),((.9,1.6,2.),2.2,.3),((0,.4,1.),1.0,.3)],w_=400);o.append(d);print('car',time.time()-t0,flush=True)
        sav([shd(r) for r in o],'car.png');Q or dump('car',o)
