"""retro-diner day clinic: mint wall, checker floor, cherry recliner; the man (cobalt shirt, grey hair), the nurse (lemon scarf, white dress)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/meltingline')
from bset import *
import geo as GG,room as RM_
D0='/home/claude/px/vid/meltingline/'
C_=dict(mint=hx('0c3038 124650 1a5e64 267a7a 36968e 50b0a0 74c6b2 9adac4 bceAd6 dcf6e8 f4fef8'),cher=hx('26040c 4c0814 780e1c a81824 d02a30 ea4840 f86c58 fe967e fec0aa fee2d4 ffffff'),
 chk0=hx('1a1c30 262a42 343a56 444c6a 566080 6a7494 808aa8 98a2ba b0b8ca ccd2de e8ecf2'),chk1=hx('5a5c70 787a8c 9698a6 b2b4be cacbd0 dedee0 eceBe8 f6f4f0 fcfbf8 ffffff ffffff'),
 cob=hx('050a2c 0a1448 102068 18308c 2244b0 325cce 4c7ae2 7299ee 9cb8f4 c8d8fa eef4fe'),ink=hx('0a0a14 12131f 1a1c2c 24273a 2f334a 3c415a 4c526c 626880 7c8298 9ca2b4 c4c8d4'),
 navy=hx('080a24 0e1236 161c4c 202864 2c367c 3a4694 4e5cac 6a78c2 8e9ad6 b8c0e8 e2e6f8'),lem=hx('4a2c04 744806 a06a0a c88e12 e6b01e f8cc34 ffde58 ffea84 fff3b2 fffada ffffff'),wh=hx('4a5474 66708e 828ca6 9ea8bc b8c0d0 ced4e0 e0e5ec eef1f5 f8fafb ffffff ffffff'),
 chr=hx('1c2434 303a4e 48546a 647288 8290a4 a0adbe bcc8d4 d4dde6 e8eef2 f8fafc ffffff'),peach=hx('5a2418 803c26 a85a38 cc7c50 e69c6c f4b888 fccea4 fee0c0 fff0dc fffaf2 ffffff'))
SKH_=hx('260f0a 48201a 6e3828 945238 b66f4c ce8c64 e2a880 f0c49e f8dcc0 feeedc fffaf2');GH=hx('0c0a10 16141c 22202a 302e3a 403e4c 545260 6c6a78 888692 a8a6b0 c8c6ce e6e4ea')
RM_.P2['hair']=GH
WHO['N']=dict(sk=SKB,hj=C_['lem'],dr=C_['navy'],sc=.96,sx=.82)
def him_(P):return [pose('h_skinc',P,SKH_,'skin','skin'),pose('h_hair',P,GH,'hair','hair'),pose('h_brow',P,GH,'x','brow'),pose('b_tee',P,C_['cob'],'cloth','tee'),pose('m_slv',P,C_['cob'],'cloth','tee2'),pose('h_trou',P,C_['ink'],'cloth','trou'),pose('h_boot',P,C_['wh'],'x','sock')]
def tash(d,mo=0.,seed=3):
    """grey moustache instead of a full beard: remove painted beard, keep the tash; tidy sideburns"""
    A=d['A'];x,y,z=np.abs(A[...,0]),A[...,1],A[...,2];nm=np.array(d['names']+['']);p=nm[d['pid']];sk=(p=='skin')&(z>.03);n=np.random.default_rng(seed).random(y.shape)
    k=sk&(x<.030)&(y>.7425+.0*x)&(y<.7560-.22*x)&(n<1.1);v=np.clip(.55+.5*d['v']+.25*(n-.5),0,.99);d['ovm'][k]=True;d['ovc'][k]=GH[(v*10).astype(int)][k]
    an=np.degrees(np.arctan2(x,A[...,2]+1e-9));k=(p=='skin')&(an>50+14*n)&(y>.775)&~((an>84)&(an<112)&(y<.825));v=np.clip(.12+.5*d['v']+.2*(n-.5),0,.99);d['ovm'][k]=True;d['ovc'][k]=GH[(v*10).astype(int)][k]
    if mo>.25:
        h=.0075+.010*mo;c=.7365;k=sk&(x<.027)&(y<c+.004)&(y>c-h);d['ovm'][k]=True;d['ovc'][k]=(92,20,30);k&=(y>c+.004-max(.0075,1.1/d['ppm']));d['ovc'][k]=(250,246,238)
    return d
def lit_(d,amb=(.60,.62,.70),cols=((.62,.54,.40),(.34,.20,.22),(.30,.34,.36)),g=(1.1,.9,.9)):
    e=d['e'];Ls=[np.minimum(q*k,1.2) for q,k in zip(d['PL'],g)];a=pal_(d,.14+.76*d['v']+.10*np.minimum(sum(Ls),1.1))*(np.array(amb)+sum(q8(L)*np.array(c) for L,c in zip(Ls,cols)));a[e]=a[e]*.10+np.array([14,10,26]);return np.clip(a,0,255).astype(np.uint8)
PLD=[((-1.8,2.4,1.6),2.6,.30),((1.9,1.4,1.0),2.0,.25),((0.,2.2,-.2),2.0,.3)]
def shot(parts,cam,faces=(),aon=None,w=300,h=520,pls=PLD,**k):
    d=render(parts,cam,w=w,h=h,aon=AO if aon is None else aon,aol=.3,edge=.014,pls=pls,line=(8,8,16));m=c=None
    for who,kw in faces:
        d2=dict(d);sk=who=='skin';d2['names']=['skin' if (sk and n=='skin') else 'hair' if (sk and n=='hair') else 'fskin' if n==who else 'zz' for n in d['names']];paint(d2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='skin' if sk else 'fskin')
        if sk:tash(d2,kw.get('mouth',0))
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:q=d2['ovm'];m|=q;c[q]=d2['ovc'][q]
    if m is not None:d['ovm'],d['ovc']=m,c
    return dict(im=lit_(d,**k),m=d['m'],name=np.array(d['names']+[''])[d['pid']],z=d['z'].astype(np.float32))
def chair(x,z,ry):
    """cherry vinyl recliner with chrome"""
    A=rot(0,ry,0);f=lambda m:mv(m,A,(x,0,z));S=GG.SEAT
    st=rbox(-.29,.29,S-.15,S+.015,-.25,.36,.05,5);bk=rbox(-.29,.29,S+.02,S+.98,-.37,-.23,.06,5);v=np.asarray(bk.vertices).copy();u=(v[:,1]-S)
    v[:,2]-=u*.20;fr=v[:,2]>-.30-u*.20;v[fr,2]+=.012*np.cos(v[fr,0]*2*np.pi/.145);bk=trimesh.Trimesh(v,bk.faces,process=False)
    ar=cat(*[rbox(s*.36-.065,s*.36+.065,S-.18,S+.23,-.28,.32,.05,5) for s in(-1,1)]);hd=mv(rbox(-.20,.20,-.09,.09,-.05,.05,.045,4),t=(0,S+.92,-.40))
    ch=cat(*[tube(bz([(s*.43,S+.20,.30),(s*.44,S+.10,.40),(s*.44,GG.FL+.10,.36),(s*.40,GG.FL+.03,.0),(s*.44,GG.FL+.06,-.34),(s*.43,S+.1,-.32)]),.017,10) for s in(-1,1)],rbox(-.32,.32,GG.FL,GG.FL+.05,-.30,.34,.02,3))
    return [(f(cat(st,ar)),None,C_['cher'],'gloss','ch1'),(f(bk),None,C_['cher'],'gloss','ch2'),(f(hd),None,C_['cher'],'gloss','ch3'),(f(ch),None,C_['chr'],'gloss','ch4')]
MON=(-.06,.98,-.90,.62,.34)      # monitor centre x,y,z, w,h
def monitor():
    x,y,z,w,h=MON;return [(rbox(x-w/2-.055,x+w/2+.055,y-h/2-.055,y+h/2+.075,z-.20,z,.05,5),None,C_['peach'],'gloss','mon'),(BX(x-w/2,x+w/2,y-h/2,y+h/2,z,z+.004),None,C_['ink'],'x','scr'),(cat(*[ball((x+w/2-.03-i*.06,y+h/2+.038,z),(.014,.014,.012)) for i in range(3)]),None,C_['cher'],'gloss','kn'),(cat(cyl((x,y+h/2+.07,z-.1),(x,3.2,z-.1),.022)),None,C_['chr'],'gloss','pole')]
def room(tr=True):
    F=GG.FL;ZB=-1.15;zz=np.arange(-1.15,4.6,.30);xx=np.arange(-2.7,2.7,.30);a=[];b=[]
    for i,x in enumerate(xx):
        for j,z in enumerate(zz):(a if (i+j)%2 else b).append(BX(x,x+.30,F-.04,F,z,z+.30))
    P=[(cat(*a),None,C_['chk0'],'gloss','f0'),(cat(*b),None,C_['chk1'],'gloss','f1'),(BX(-2.7,2.7,.12,2.6,ZB-.06,ZB),None,C_['mint'],'wall','wall')]
    P.append((cat(*[rbox(x,x+.115,F+.10,.06,ZB-.02,ZB+.012,.006,1) for x in np.arange(-2.7,2.7,.12)]),None,C_['wh'],'x','tile'));P.append((cat(BX(-2.7,2.7,.06,.13,ZB,ZB+.03),BX(-2.7,2.7,F,F+.10,ZB,ZB+.03)),None,C_['cher'],'gloss','band'));P.append((cat(BX(-2.7,2.7,.155,.17,ZB,ZB+.02),BX(-2.7,2.7,.19,.205,ZB,ZB+.02)),None,C_['chr'],'gloss','strip'))
    if tr:   # chrome trolley
        x,z=.93,-.72;P.append((rbox(x-.24,x+.24,F+.12,-.02,z-.20,z+.20,.02,3),None,C_['chr'],'gloss','tr'));P.append((cat(*[rbox(x-.21,x+.21,F+.17+i*.18,F+.33+i*.18,z+.20,z+.215,.006,2) for i in range(4)]),None,C_['lem'],'gloss','dr'));P.append((cat(*[cyl((x-.07,F+.26+i*.18,z+.235),(x+.07,F+.26+i*.18,z+.235),.009) for i in range(4)],*[ball((x+s*.2,F+.05,z+t*.15),(.03,.05,.05)) for s in(-1,1) for t in(-1,1)]),None,C_['ink'],'gloss','hn'))
        P.append((cat(rbox(x-.2,x-.05,-.02,.10,z-.1,z+.05,.01,2)),None,C_['cob'],'x','bx'));P.append((cat(mv(lathe([(.001,0),(.03,0),(.032,.09),(.018,.11),(.018,.13),(.001,.13)],20),t=(x+.06,-.02,z)),mv(lathe([(.001,0),(.025,0),(.027,.07),(.015,.09),(.015,.105),(.001,.105)],20),t=(x+.14,-.02,z+.05))),None,C_['mint'],'gloss','bt'))
    # pendant lamps, round clock
    for lx in(-1.05,.80):P.append((cat(mv(lathe([(.02,.16),(.05,.14),(.16,.02),(.17,0),(.15,.0),(.02,.12)],30),t=(lx,1.60,-.55)),cyl((lx,1.75,-.55),(lx,3.,-.55),.006,6)),None,C_['cher'],'gloss','lp'));P.append((ball((lx,1.61,-.55),(.055,.05,.055)),None,C_['lem'][[9]*11],'flatc','lb'))
    return P
CX,CZ,CRY=-.30,.10,22
def seated(q=0.,arm=0,neck=(0,0,0)):
    """q 0 upright .. 1 thrown back laughing; arm 0 hands on rests, 1 slap knee up, 2 slap knee down, 3 gesture"""
    A=rot(0,CRY,0);r=np.array([CX,GG.SEAT+.095,CZ])+A@np.array([0,0,-.10]);P=dict(GG.SITP,rroot=(0,CRY,0),root=tuple(r),waist=(-4-9*q,0,0),neck=(neck[0]+4-20*q,neck[1],neck[2]),hipL=(-86,0,-9),hipR=(-86,0,9),knL=(82,0,0),knR=(82,0,0),shL=(-22,0,-22),elL=(-52,0,0),shR=(-22,0,22),elR=(-52,0,0))
    RR=((-.355,.165,.27),(.05,-.05,1.),(0,-1,0));LL=((.355,.165,.27),(-.05,-.05,1.),(0,-1,0))
    if arm==1:RR=((-.20,.36,.36),(.35,.35,.8),(.2,-1,0))
    if arm==2:RR=((-.13,.115,.40),(.35,-.1,1.),(0,-1,0))
    if arm==3:RR=((-.34,.34,.36),(-.25,.9,.4),(.9,.1,.4));LL=((.34,.30,.36),(.25,.9,.4),(-.9,.1,.4))
    return hands_(P,R=RR,L=LL)
CW=camera(-4,9,158,(.10,.20,0))
def nurseP(k,x=.62,z=-.05):
    P=nurseP0(k,x,z)
    if k==0:P=hands_(P,R=((-.02,.17,.225),(.95,-.1,.3),(.0,.1,-1)),L=((.03,.17,.20),(-.95,-.1,.3),(.0,.1,-1)))
    return P
def nurseP0(k,x=.62,z=-.05):
    """k: 0 listens to him, 1 half turned with wide eyes, 2 off she goes"""
    return [base('N',root=(x,0,z),rroot=(0,-42,0),neck=(6,-6,5),waist=(3,0,0),shL=(-24,0,-6),elL=(-74,0,0),shR=(-24,0,6),elR=(-74,0,0)),base('N',root=(x,0,z),rroot=(0,-6,0),neck=(2,-38,0),waist=(2,0,0),shL=(-10,0,-24),elL=(-60,0,0),shR=(-10,0,24),elR=(-60,0,0)),base('N',root=(x+.06,0,z),rroot=(0,58,0),neck=(4,-20,0),waist=(14,0,0),shL=(34,0,-14),elL=(-70,0,0),shR=(-44,0,12),elR=(-80,0,0))][k]
def runP(i,n=8,x=.62,z=-.05,ry=78,**k):
    s=math.sin(2*math.pi*i/n);return base('N',root=(x,.030*abs(math.cos(2*math.pi*i/n)),z),rroot=(0,ry,0),neck=(-4,k.get('look',0),0),waist=(15,0,0),shL=(46*s-4,0,-12),shR=(-46*s-4,0,12),elL=(-78,0,0),elR=(-78,0,0))
def nur_(P,ph=None,amp=0.):P=dict(dict(twL=-140.,twR=140.) if P['elL'][0]==-78 or P['elL'][0]==-60 or P['elL'][0]==-70 else {},**P) if False else (dict(P,twL=-140.,twR=140.) if P['elL'][0] in(-78,-60,-70) else P);r,P=W('N',P,ph,amp);return hj(r)
if __name__=='__main__':
    a=sys.argv[1:]
    if T:
        o=[shot(room()+monitor()+chair(CX,CZ,CRY)+him_(seated(0,0))+nur_(nurseP(0)),CW,(('skin',dict(mouth=.3)),('fskinN',dict()))),shot(room()+monitor()+chair(CX,CZ,CRY)+him_(seated(1,1))+nur_(nurseP(1)),CW,(('skin',dict(mouth=1.,o=.2)),('fskinN',dict(brow=.6)))),shot(room()+monitor()+chair(CX,CZ,CRY)+him_(seated(.5,3))+nur_(runP(2),2/8,1.7),CW,(('skin',dict(mouth=.7)),('fskinN',dict(brow=.3))))]
        cv2.imwrite(D0+'t/room.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.7,fy=1.7,interpolation=0));print(time.time()-t0)
