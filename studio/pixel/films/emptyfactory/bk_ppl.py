"""him with other people, posed and clothed: day one with the doctor / on the phone at the office window / in the hospital bed / see-through (clothed) from neck to hips"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
import ent0
from ent0 import *
import ward as WD_
T='test' in sys.argv;AO=4 if T else 12
EM=hx('04201a 083428 0e4c3a 16684c 208460 34a078 56ba92 84d2b0 b4e6d0 dcf6ea ffffff');Q['em']=EM;Q['hr']=hx('060405 0c0809 140e10 1d1518 281e21 35292c 453739 584848 6f5d5b 8a7674 aa9894')
Q['dn']=hx('080c1c 101830 1a2648 263660 34487a 465e92 5e78aa 7c96c0 a0b6d4 c6d4e6 eef4fa');SKX=SKB
CLAY=hx('14102a 201a3e 30285a 433876 584c92 7064ac 8a80c2 a69ed4 c4bee4 e0dcf2 fafaff');SAF=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2')
WHO['D']=dict(sk=SKH,hj=hx('2a0818 48102a 6c1c3e 902c54 b0446c c86484 dc88a0 ecacbc f6ccd6 fce6ea ffffff'),dr=U_['plum'],sc=.98,sx=.82)
WHT=hx('6a7080 8a90a0 a8aebc c2c8d2 d8dce4 e8ecf0 f4f6f8 fcfdfe ffffff ffffff ffffff');RD=hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff')
_t=RAW['h_trou'];_v=np.asarray(_t.vertices).copy();_k=ss_(_v[:,1],-.05,.03);_v[:,0]*=1-.16*_k;_v[:,2]=(_v[:,2]+.02)*(1-.27*_k)-.02;_t.vertices=_v
lerp_=lambda a,b,k:np.array(a)*(1-k)+np.array(b)*k
def move(m,R,t):return trimesh.Trimesh(np.asarray(m.vertices)@np.asarray(R).T+np.array(t),m.faces,process=False)
def dayone():
    P=[(BX(-2.2,2.2,FL_-.05,FL_,ZW,2.),None,U_['lino'],'floor','floor')];a,b,y0,y1=-.98,-.34,.50,1.50
    P.append((cat(BX(-2.2,a,.22,2.4,ZW-.06,ZW),BX(b,2.2,.22,2.4,ZW-.06,ZW),BX(a,b,.22,y0,ZW-.06,ZW),BX(a,b,y1,2.4,ZW-.06,ZW)),None,CLAY,'wall','wall'));P.append((BX(-2.2,2.2,FL_,.22,ZW-.06,ZW),None,SAF,'wall','dado'));P.append((BX(-2.2,2.2,.20,.25,ZW,ZW+.025),None,WHT,'x','rail'))
    P.append((cat(BX(a-.045,a,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(b,b+.045,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(a,b,y1,y1+.045,ZW-.05,ZW+.03),BX(a-.08,b+.08,y0-.05,y0,ZW-.05,ZW+.08),BX((a+b)/2-.012,(a+b)/2+.012,y0,y1,ZW-.05,ZW)),None,WHT,'x','win'));P.append((BX(a-.02,b+.02,y0-.02,y1+.02,ZW-.09,ZW-.08),None,WHT,'x','tsky'))
    P.append((BX(-.14,.20,.70,1.04,ZW,ZW+.02),None,WHT,'x','cal'));P.append((BX(-.14,.20,.94,1.06,ZW,ZW+.03),None,RD,'x','calt'))
    P.append((cat(rbox(-.42,.08,-.45,.40,-.36,-.24,.05,5)),None,U_['burg'],'gloss','chair'))
    CE=camera(-4,4,330,(.10,.50,0));o=[]
    HP=dict(root=(-.17,-.10,-.02),rroot=(0,26,0),neck=(2,10,0),waist=(-2,0,0),sc=1.,sx=.88,twL=0.,twR=0.,shL=(2,0,-10),elL=(-20,0,0),shR=(0,0,10),elR=(-20,0,0));h=man(HP,'em','dn',SKX,'hr')
    for k in((1.,) if T else (0.,.5,1.)):
        DP=base('D',root=(.40,-.02,.10),rroot=(0,-62,0),neck=(8+4*k,6,0),waist=(4,0,0),shL=(2,0,-12),elL=(-22,0,0),shR=(2,0,12),elR=(-14,0,0));R0=rot(*DP['rroot']);tg=lerp_((.20,.24,.26),(.10,.45,.30),k);rel=(tg-np.array(DP['root']))@R0;DP=hands_(DP,R=(tuple(rel),(-.2,.5,.85),(-.9,.3,-.3)))
        d,_=doctor(DP);g=hpt(DP,'R');bx=rbox(-.082,.082,-.050,.050,-.022,.022,.006,3);st=cat(BX(-.083,.083,-.046,-.022,-.0235,.0235),);R=rot(-6,8,10);c=g+np.array([-.030,.045,.035]);ps=[(move(bx,R,c),None,WHT,'x','dbox'),(move(st,R,c),None,RD,'x','dstr')]
        q=shot(P+h+d+ps,CE,(('skin',dict(brow=.2,mouth=0.)),('fskinD',dict(brow=.2,mouth=.35*(k==.5)))),aon=AO,g=(1.05,.95));q['cal']=proj(CE,np.array([(-.14,1.06,ZW+.03),(.20,.70,ZW+.03)]))[:,:2];q['box']=proj(CE,c[None])[0,:2];o.append(q);print('dayone',k,time.time()-t0,flush=True)
    return o
NW=hx('06081e 0c1030 141a48 1e2660 2a3478 3a4690 5060aa 7080c0 98a4d6 c4cce8 f0f4fc')
def office():
    z=-1.15;P=[(BX(-3,3,FL_-.05,FL_,z,2.),None,NW,'floor','floor')];x0,x1,y0,y1=-.62,1.5,-.02,1.55
    P.append((cat(BX(-3,x0,FL_,2.6,z-.05,z),BX(x0,3,FL_,y0,z-.05,z),BX(x0,3,y1,2.6,z-.05,z)),None,NW,'wall','wall'));P.append((BX(x0-.1,3,y0-.1,y1+.1,z-.32,z-.30),None,NW,'x','tsky'));P.append((cat(*[BX(x-.016,x+.016,y0,y1,z-.05,z+.02) for x in(x0,x0+.53,x0+1.06)],BX(x0-.02,3,y0-.04,y0,z-.05,z+.06),BX(x0,3,.98,1.004,z-.05,z+.01)),None,SAF,'x','win'))
    dy=-.14;P.append((cat(rbox(-1.6,-.22,dy-.035,dy,-1.0,-.42,.012,3)),None,SAF,'x','desk'));P.append((cat(BX(-.30,-.26,FL_,dy-.03,-.95,-.91),BX(-.30,-.26,FL_,dy-.03,-.50,-.46)),None,NW,'x','dl'))
    P.append((cat(rbox(-.80,-.30,dy+.12,dy+.44,-.90,-.87,.012,3),cyl((-.55,dy,-.89),(-.55,dy+.2,-.89),.018)),None,NW,'gloss','mon'));P.append((BX(-.785,-.315,dy+.135,dy+.425,-.871,-.865),None,EM,'flatc','screen'));return P
def phone_():
    C=camera(-8,4,262,(.04,.47,0));bg=office();o=[]
    HP=dict(root=(.06,0,0),rroot=(0,-16,0),neck=(6,-6,-6),waist=(0,0,0),sc=1.,sx=.92,twL=0.,twR=0.,shL=(2,0,-10),elL=(-14,0,0),shR=(0,0,12),elR=(-20,0,0));LO=hands_(HP,R=((-.13,.34,.30),(.25,.75,.35),(.15,.35,-.9)))
    HI=hands_(HP,R=((-.125,.735,.035),(.10,.95,-.15),(.95,.0,.1)));ks=(0.,1.) if T else (0.,.35,.7,1.)
    for k in ks:
        P={q:(tuple(lerp_(LO[q],HI[q],k)) if np.ndim(LO[q]) else float(LO[q])*(1-k)+float(HI[q])*k) for q in LO};g=hpt(P,'R');n=poser(P)(np.array([[-.32,.1,0]]),'h_skinc');ph=rbox(-.036,.036,-.074,.074,-.005,.005,.004,3);R=rot(-14*(1-k),-16+(-70)*k,8*k) if 1 else 0;c=g+lerp_((.0,.05,.028),(.022,.0,.012),k);pp=(move(ph,R,c),None,RD,'gloss','phone')
        q=shot(bg+man(P,'em','dn',SKX,'hr')+[pp],C,(('skin',dict(brow=.5*(1-k),mouth=.3*k)),),aon=AO,g=(1.0,1.1));o.append(q);print('phone',k,time.time()-t0,flush=True)
    return o
def bed():
    WD_.V_.update(cur=hx('0c1836 14244c 1e3464 2a467e 3a5c98 5076b0 6e94c6 92b2d8 b8cee8 dce8f4 ffffff'),apri=hx('20122c 341e44 4a2e5e 624078 7c5692 966eaa b08ac0 c8a8d4 dec8e6 f0e4f4 ffffff'));base_=WD_.ward()+WD_.hbed()
    PR=dict(PRP,root=(0,.035,-.10),sc=1.,sx=.92,twL=0.,twR=0.,shR=(4,0,13),elR=(-20,0,0),shL=(4,0,-13),elL=(-18,0,0),neck=(10,-34,4));GN=hx('1c2c44 2c425e 406080 5a7e9e 789cb8 98b8ce b6d0e0 d2e4ee e8f2f8 f8fcff ffffff');RAW['gown']=RAW['h_shirt'];h=man(PR,'em','dn',SKX,'hr');h=[(m,v,GN if n in('h_shirt','shirt') else p,s,n) for m,v,p,s,n in h];print([q[4] for q in h])
    bl=grid(lambda u,v:(lp(-.40,.40,u),MT+.085+.22*math.exp(-((u-.5)/.30)**4)*(1-.35*v)+.010*math.sin(u*22+v*9)-.16*abs(2*u-1)**7,lp(-.10,1.0,v)),70,60);bl=(bl,None,EM,'cloth','blank')
    C=camera(76,10,200,(.4,.52,-.16));o=[]
    ln=[(.55,1.27,-.90),(.53,.9,-.80),(.48,.5,-.55),(.30,.28,-.25)];
    v=[q for q in h if q[4]=='h_skinc' or q[4]=='skin'][0]
    f=poser(PR);w=f(np.array([[.375,.12,.03]]),'h_skinc')[0];pts=np.array([(.55,1.28,-.90),(.545,1.0,-.88),(.50,.62,-.62),(.44,.34,-.30),tuple(w)]);from scipy.interpolate import CubicSpline;cs=CubicSpline(np.linspace(0,1,5),pts)(np.linspace(0,1,40));tb=(cat(*[cyl(a,b,.006,6) for a,b in zip(cs,cs[1:])]),None,WHT,'x','line')
    q=WD_.shot(base_+h+[bl,tb],C,aon=AO,faces=(('skin',dict(brow=.2,mouth=0.,bd=False)),));q['line']=proj(C,cs)[:,:2];q['bag']=proj(C,np.array([(.55,1.42,-.90)]))[0,:2];q['_']=0;print('bed',time.time()-t0,flush=True);return q
def glass():
    S_=860.;h=1000;cy=.42;P=man(dict(sc=1.,sx=1.,shL=(0,0,-5),shR=(0,0,5)),'em','dn',SKX,'hr');d=render(P,dict(R=nview(0,0),c=np.array([0,cy,0.]),ppm=S_),w=300,h=h,aon=AO,aol=.3,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o=dict(v=d['v'].astype(np.float32),m=d['m'],e=d['e'],S=S_,cy=cy,names=d['names'],pid=d['pid'].astype(np.int8))
    cam=dict(ext=h/S_,cen=(0,cy,0),w=300,h=h,yaw=0,pitch=0,aol=.03,aon=AO,edge=.02);g=lambda q:{k:q[k] for k in('im','m')}
    o['pel']=g(sprite([('pelvis','.','bone','bone')],**cam));o['lar']=g(sprite([('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage')],**cam));o['org']=g(sprite([('lung','.','lung','lung'),('liver','.','liver','lobe')],**cam));print('glass',time.time()-t0,flush=True);return o
if __name__=='__main__':
    for k in [a for a in sys.argv[1:] if a!='test']:
        o=globals()[k]();pickle.dump(o,open(A_+k+('_t' if T else '')+'.pkl','wb'))
        if k=='glass':a=(o['v']*200).astype(np.uint8)[...,None].repeat(3,2);[a.__setitem__(o[q]['m'],o[q]['im'][o[q]['m']]) for q in('pel','org','lar')]
        elif k=='bed':a=WD_.flatv(o)
        else:a=np.concatenate([q['im'] for q in o],1)
        cv2.imwrite(HERE+'t/'+k+'.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0) if k!='glass' else a[...,::-1])
