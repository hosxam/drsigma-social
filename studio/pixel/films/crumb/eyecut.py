"""his right eye cut from front to back, seen from his right (front = right). the small artery comes in through the nerve"""
from geo import *
from fork import RCS,crumb,_co
X,Y=X_,Y_
GX,GY,GR=172,212,104
D=np.hypot(X-GX,Y-GY);A=np.arctan2(Y-GY,X-GX)
NP=bez([(-30,300),(20,270),(50,240),(76,226)],14);ND,NU=polyd(X,Y,NP);NH=17.
AP=np.concatenate([bez([(6,383),(10,352),(18,318),(22,281)],14),bez([(22,281),(40,254),(58,236),(82,224)],14)[1:]])      # artery: up into the nerve, then to the disc
RI=GR-20
def arc(a0,a1,r,n=26):a=np.linspace(a0,a1,n);return np.stack([GX+r*np.cos(a),GY+r*np.sin(a)],-1)
ad=math.atan2(224-GY,82-GX)%(2*math.pi)
B1=np.concatenate([[AP[-1]],arc(ad+.12,ad+1.62,RI-4)]);B2=np.concatenate([[AP[-1]],arc(ad-.12,ad-1.55,RI-4)])
OPH=bez([(-30,404),(30,378),(110,366),(200,392),(320,470)],24)
def tubem(P,r):d,u=polyd(X,Y,P);return d,u,d<r
def _base(lit):
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,12,4);fat=cells(H,W,13,12,hx('4a2418 7a4420 a8702c d0a044 ecca70'),(34,14,14),seed=3,jit=.42);fat=(fat[0] if isinstance(fat,tuple) else fat).astype(np.uint8);im[:]=np.clip(fat*np.clip((.46+.10*nb-.0012*np.abs(X-120))[...,None],.22,.7)+np.array([4,2,14]),0,255).astype(np.uint8)
    cor=np.hypot((X-(GX+62))/60.,(Y-GY)/58.);de=np.minimum(D-GR,(cor-1)*59);ay=np.abs(Y-GY)
    xs=np.where(ay<112,GX+30+0*Y,GX+30)+0.;surf=np.where(ay<104,-9,GX+118-10*np.sin((ay-104)*.03))   # skin of brow and cheek
    lid=(X>GX+34)&(de>1.5)&(de<(17-.05*np.clip(104-ay,0,60))*np.clip((X-GX-34)/34,0,1)**.6)&(ay>40);air=(X>GX+34)&(de>=1.5)&~lid&((ay<=104)|(X>surf)|(X>GX+118))&(X>GX+52)
    im[air]=ramp(np.clip(.36+.10*nb+.0016*(X-230),0,.99),hx('0a1424 122238 1c344e 284a66 3a6484'),.9)[air]
    sk=(ay>104)&(X<=surf)&(X>surf-9)|lid;v=np.where(lid,.80-.045*de+.05*n,.55+.04*(X-surf+9)+.05*n);im[sk]=ramp(np.clip(v,0,.99),hx('4a1c18 8a4028 c47848 eaa872 fcd4a4'),.8)[sk];e=dil(sk)&~sk&~(cor<1.02);im[e&(D>GR)]=(40,14,16)
    for s in(-1,1):
        ex,ey=GX+62+60*1.12*math.cos(.72),GY+s*58*1.12*math.sin(.72)
        for j in range(4):cv2.polylines(im,[bez([(ex-j*3,ey+s*j*2),(ex+12-j*2,ey+s*(0+j*3)),(ex+22-j*2,ey+s*(12+j*5))],8).round().astype(np.int32)],False,(24,10,12),1)
    # nerve
    k=ND<NH+6;im[k]=ramp(np.clip(.62-.03*(ND-NH)+.10*n,0,.99),hx('4a3a34 8a7460 c4ac8c ecdcbc'),.8)[k];k=ND<NH;im[k]=ramp(np.clip(.55+.16*np.sin(ND*1.5+n*.5)+.05*n-.012*ND,0,.99),hx('6a4a1c 9c7430 ccA04c ecca7c fcecb8'.lower()),.8)[k]
    for a in(NH,NH+6):im[np.abs(ND-a)<.8]=(40,24,18)
    # muscles above and below
    for s,yy in((-1,GY-GR-6),(1,GY+GR+4)):
        P=bez([(-20,yy+s*4),(70,yy-s*4),(150,yy+s*0),(214,yy-s*24)],14);d,u=polyd(X,Y,P);h=15-9*u;k=(d<h)&(D>GR);im[k]=ramp(np.clip(.52+.20*np.sin(d*1.4+3*np.sin(u*9))*1+.08*n-.02*d,0,.99),hx('34060e 6a1420 a42c30 d4584c f49a80'),.8)[k];im[(np.abs(d-h)<.8)&(D>GR)]=(30,6,14)
    g=D<GR;disc=ND<9
    sc=(D>=GR-9)&g;im[sc]=ramp(np.clip(.74+.07*n-.10*np.cos(A-.9)+.0*X,0,.99),hx('6a5e70 a498a6 d2c8cc f4eee6 ffffff'),.8)[sc]
    ch=(D>=GR-14)&(D<GR-9);im[ch]=ramp(np.clip(.42+.25*np.sin(A*70+n)+.08*n,0,.99),hx('2a0610 5c1018 90241e b84430'),.8)[ch]
    # cornea, chamber
    co=(cor<1)&(X>GX+70)&(D>=GR-9)|((cor<1)&(X>GX+84));im[co]=ramp(np.clip(.5+.08*nb,0,.99),hx('16405c 246488 3c8cb0 7cc4d8'),.8)[co];ri=co&(cor>.90);im[ri]=ramp(np.clip(.72+.1*n-.004*(Y-GY),0,.99),hx('4a7c98 84b8cc c4e8ec f8ffff'),.8)[ri];im[(np.abs(cor-1)<.012)&(X>GX+76)]=(14,30,46)
    vi=(D<GR-20)&~(X>GX+66);vv=.36+.07*nb+.03*n-.0016*(X-GX)*(-1);pal='1a1236 2a1c54 40307a 5c4a9c 8070bc' if lit else '08060e 0e0c18 161422 201e30 2c2a40'
    im[vi]=ramp(np.clip(vv+.12*np.exp(-((D-(GR-22))/14)**2),0,.99),hx(pal),.9)[vi]
    # retina
    re=(D>=GR-20)&(D<GR-14)&(X<GX+62);v=.62+.13*np.sin(A*120)+.08*n-.06*(D-(GR-17));im[re]=ramp(np.clip(v,0,.99),hx('a83c1c dc6a2c f8a248 ffd488 fff6cc' if lit else '141420 22222e 343440 484852 5e5e66'),.8)[re];im[(np.abs(D-(GR-20))<.7)&(X<GX+62)]=(90,26,16) if lit else (8,8,14)
    k=disc&(D>GR-26)&(D<GR);im[k]=ramp(np.clip(.66+.08*n,0,.99),hx('c08040 ecb868 fce4a4 fffbe0' if lit else '4a463e 6e6858 8e8672 aaa28a'),.8)[k]
    # iris, lens
    for s in(-1,1):
        k=(np.abs(X-(GX+80)-.02*np.abs(Y-GY))<4.5)&((Y-GY)*s>17)&((Y-GY)*s<60)&(cor<1.05);im[k]=ramp(np.clip(.5+.25*np.sin(Y*.9)-.05*(X-GX-80),0,.99),hx('2a1208 5a2c10 8e5420 c48a44'),.8)[k];im[dil(k)&~k&(cor<1)]=(20,8,10)
        k=np.hypot((X-(GX+66))/9.,(Y-(GY+s*58))/13.)<1;im[k]=ramp(np.clip(.5+.2*np.sin(Y*1.1)+.1*n,0,.99),hx('3a0c12 7a1e22 b04838 dc8060'),.8)[k];im[dil(k)&~k&(D<GR-9)]=(24,6,12)
        P=np.array([(GX+64,GY+s*48),(GX+66,GY+s*38)]);
        for j in range(4):cv2.line(im,(GX+60+j*3,GY+s*47),(GX+62+j*3,GY+s*34),(214,206,180),1)
    le=np.hypot((X-(GX+66))/17.,(Y-GY)/37.);k=le<1;im[k]=ramp(np.clip(.60+.10*np.cos(le*16)-.16*le+.004*(GX+66-X)-.003*(Y-GY),0,.99),hx('5a5a3c 9a9868 d0cc98 f2f0cc ffffff'),.8)[k];im[np.abs(le-1)<.035]=(40,38,30)
    # vessels: walls and lumen
    for P,r in((OPH,12),(AP,8.5),(B1,5),(B2,5)):
        d,u=polyd(X,Y,P);rr=r*(1-.45*u) if r==5 else r;k=d<rr;edge=(d>=rr)&(d<rr+1.4);VM.append((P,r))
        im[edge]=(28,5,12);im[k]=ramp(np.clip(.74-.05*(rr-d)*0-.012*(Y%1)+.05*n,0,.99),ARTP if lit or r>5 else hx('24201f 38322f 4c4440 645a54 7a7068'),.8)[k]
    for P,r in((OPH,12),(AP,8.5),(B1,5),(B2,5)):
        d,u=polyd(X,Y,P);rr=(r*(1-.45*u) if r==5 else r)-(2.6 if r>5 else 1.4);k=d<rr;im[k]=ramp(np.clip(.35+.03*(rr-d)+.06*n,0,.99),hx('2a0612 4a0a1a 6e1220 921c28 b02c32') if lit or r>5 else hx('140c12 1c1218 261a20 302228'),.8)[k]
    return im
VM=[];LIT=_base(True);DRK=_base(False)
def al(P):return np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
_L={id(P):al(P) for P in(OPH,AP,B1,B2)}
def on(P,q):L=_L[id(P)];return float(np.interp(q*L[-1],L,P[:,0])),float(np.interp(q*L[-1],L,P[:,1]))
JAM=.80
_r=np.random.default_rng(4);CO=[(_r.uniform(),_r.uniform(-1,1),_r.integers(8)) for i in range(34)]
_sm=[[cv2.resize(q,(z,z),interpolation=0) for q in RCS[0]] for z in(7,9,12)]
def eye(t,lit,jam=1.,frag=0.,crumb_at=None):
    """lit 0..1 picture on the retina; jam 1 = the artery is blocked; frag 0..1 the pieces wash through"""
    im=DRK.copy();b=BB(H,W);
    sweep=np.clip(lit*1.5-np.abs(((A-ad+np.pi)%(2*np.pi))-np.pi)/np.pi*.5,0,1);k=b<sweep;im[k]=LIT[k]
    # light that comes in through the lens, upside down on the back wall
    if lit>.02:
        x0,x1=GX+66,GX-80;f=np.clip((x0-X)/(x0-x1),0,1);yc=GY-4;h_=2+26*np.abs(f-.12);k=(X<GX+50)&(D<GR-21)&(np.abs(Y-yc)<h_)&(b<.34*lit*(.8+.2*math.sin(t*5)));im[k]=np.clip(im[k]*.5+np.array([255,226,140])*.55,0,255).astype(np.uint8)
    k=(X>GX+84)&(np.abs(Y-GY)<16+.24*(X-GX-84))&(b<.30);im[k]=np.clip(im[k]*.55+np.array([255,236,170])*.5,0,255).astype(np.uint8)
    for i,(u,o,j) in enumerate(CO):
        q=(u+t*.55)%1
        if i<16:x,y=on(OPH,q);M.spr(im,_sm[2][int(j+t*5)%8],x+o*4,y+o*5)
        elif i<26:
            if jam>.5:q=min(q*1.0,JAM-.10-.055*(i-16)) if q>JAM-.62+.0 else q
            x,y=on(AP,q);M.spr(im,_sm[1][int(j+t*(5 if jam<.5 else 1))%8],x+o*2,y+o*2+(.8*math.sin(t*8+i) if jam>.5 else 0))
        elif jam<.5:x,y=on((B1,B2)[i%2],q);M.spr(im,_sm[0][int(j+t*5)%8],x,y)
    if jam>.5:
        x,y=on(AP,JAM);w=math.sin(t*9)*.8;crumb(im,x+w,y-w,23,30+3*math.sin(t*7),.75,t)
    elif frag<1:
        r=np.random.default_rng(2)
        for i in range(9):
            P=(B1,B2)[i%2];s=r.uniform(.6,1.3);f=frag*s*1.4;x,y=on(AP,min(1,JAM+f*.6)) if f<.33 else on(P,min(1,(f-.33)/.9));z=lp(11,4,cl(f));crumb(im,x+r.uniform(-2,2),y+r.uniform(-2,2),z,t*200+i*40,.5 if f<.5 else 0,t)
    return im
# ------------------------------------------------ the back of a healthy right eye: disc on the examiner's right
def _fund():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,22,6);cx,cy=150,240;R=np.hypot(X-cx,Y-cy)
    v=.56+.05*nb+.03*n-.0010*R;im[:]=ramp(np.clip(v,0,.99),hx('6a1408 a02c10 d0501c ee7c30 fcac58 ffd890'),.9)
    mx,my=112,248;d=np.hypot(X-mx,Y-my);k=BB(H,W)<.75*np.exp(-(d/24)**2);im[k]=(im[k]*.62).astype(np.uint8);im[d<2]=(255,214,140)
    dx,dy=206,236;P=[]
    for s in(-1,1):
        Z=bez([(dx,dy),(dx-6,dy+s*46),(dx-70,dy+s*104),(dx-150,dy+s*88),(dx-190,dy+s*40)],30);N_=bez([(dx,dy),(dx+12,dy+s*40),(dx+42,dy+s*80),(dx+80,dy+s*120)],20)
        br=lambda Q,i,*q:bez([Q[i]]+[Q[i]+np.array([a,s*b]) for a,b in q],16)
        P+=[(Z,3.4),(N_,2.6),(br(Z,7,(-2,30),(4,70),(-14,110)),1.9),(br(Z,14,(-16,20),(-30,50),(-60,80)),1.8),(br(Z,11,(-14,-4),(-26,-14),(-36,-36)),1.3),(br(Z,18,(-12,-8),(-22,-24),(-20,-44)),1.2),(br(Z,3,(-14,2),(-30,-2),(-46,4)),1.0),(br(N_,9,(2,26),(16,50),(20,90)),1.4)]
    for i,(Q,r) in enumerate(P):
        for off,c1,c2,w in((5,(84,8,22),(120,18,34),1.25),(0,(176,24,20),(255,150,100),.9)):
            q=Q+np.array([off,off*.4]);d,u=polyd(X,Y,q);rr=r*w*(1-.55*u);im[d<rr]=c1;im[(d<rr*.35)&(u<.85)]=c2
    d=np.hypot((X-dx)/19.,(Y-dy)/22.);k=d<1;im2=ramp(np.clip(.60+.26*np.exp(-(d/.42)**2)+.04*n,0,.99),hx('d88030 f4b050 fcd888 fff4c8 ffffff'),.8);kk=k&~((im[...,0]<200)&(d>.45)&(im[...,1]<60));im[kk]=im2[kk];im[np.abs(d-1)<.05]=(190,84,36)
    return im
FUND=_fund();VSM=(FUND[...,0]<200)&(FUND[...,1]<60)&(FUND[...,2]>16);FA_=np.hypot(X-150,Y-240)
def fundus(t,op):
    """seen through the doctor's scope; op 0..1 opening"""
    im=FUND.copy();sx,sy=150+30*math.sin(t*1.9),240+22*math.cos(t*1.4);g=np.hypot(X-sx,Y-sy);k=(BB(H,W)<.55*np.exp(-(g/70)**2));im[k]=np.minimum(255,im[k].astype(int)+[26,30,30]).astype(np.uint8);k=(g>84)&(BB(H,W)<.45);im[k]=(im[k]*.66).astype(np.uint8)
    p=(t*1.25)%1;d=np.hypot(X-206,Y-236);k=(np.abs(d-22-p*120)<7)&VSM;im[k]=(236,50,44)
    R=112*op;o=FA_>R;im[o]=(8,7,12);k=(FA_>R)&(FA_<R+11);im[k]=ramp(np.clip(.5-.3*np.cos(np.arctan2(Y-240,X-150)-.9)+.0*X,0,.99),hx('14161e 303644 5c6678 98a4b4 dce4ea'),.7)[k];im[(np.abs(FA_-R)<1.2)|(np.abs(FA_-R-11)<1.2)]=(4,4,8);return im
if __name__=='__main__':
    o=[eye(.4,1.,0,1.),eye(1.,0.,1.),eye(1.4,.5,0,.35),fundus(.6,1.)];cv2.imwrite('/home/claude/px/vid/crumb/t/eye.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
