"""front of the head on the true section: nose with its three shelves, thin roof, palate, tongue. metres (z,y)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from sect import *
import comp as CP
P='/home/claude/px/vid/leakyroof/'
PROF=pickle.load(open(P+'a/outline.pkl','rb'))
MUC=hx('2c0a18 54162a 80283e a84254 c8646c de8a88 f0b0a6 fbd4c8 fff0e8')
AIR=hx('12060e 1e0c18 2c1424 3c1e30')
TNG=hx('2a0a14 4e1622 782a34 a0444a c06460 d88a7e ecb2a2 f8d8cc')
CRIB=[(.0530,.8080),(.0600,.8080),(.0660,.8086),(.0730,.8092)]   # under-side of the thin plate
NOSE=[(.1335,.7600),(.1345,.7660),(.1320,.7725),(.1265,.7805),(.1190,.7900),(.1110,.7985),(.1030,.8030),(.0930,.8045),(.0830,.8060),(.0755,.8062),(.0730,.8068),(.0660,.8066),(.0600,.8060),(.0530,.8056),(.0522,.8000),(.0505,.7880),(.0480,.7800),(.0430,.7755),(.0360,.7725),(.0290,.7660),(.0235,.7560),(.0210,.7440),(.0205,.7300),(.0205,.7100),(.0200,.6950),(.0290,.6950),(.0290,.7150),(.0310,.7270),(.0350,.7330),(.0420,.7420),(.0500,.7490),(.0560,.7510),(.0800,.7512),(.1020,.7520),(.1120,.7550),(.1200,.7585),(.1215,.7560),(.1260,.7540),(.1320,.7550)]
FLOW=[(.0640,.8120),(.0645,.8075),(.0700,.8010),(.0820,.7930),(.0960,.7845),(.1080,.7745),(.1180,.7660),(.1250,.7605),(.1262,.7570)]
SQ=lambda z:z-.0060*(lambda k:k*k*(3-2*k))(np.clip((z-.085)/.027,0,1))
def spoly(pts,Z,Y,S,z0,yt,n=300,sq=False):
    if sq:pts=[(float(SQ(a)),b) for a,b in pts]
    Q=np.array(pts+[pts[0]],float);return poly(spl(Q,n),Z,Y,S,z0,yt)
def face(L):
    S,z0,yt,w,h=[L[k] for k in('S','z0','yt','w','h')];Z,Y=L['Z'].astype(float),L['Y'].astype(float);k=S/1350.
    im=L['im'].copy();bg=rmp(np.clip(.30+.09*smn(h,w,26*k,3)+.03*smn(h,w,5*k,4),0,.99),hx('050c12 08141c 0c1e28 122a36 1a3846'),.9)
    # true skin outline
    o=np.zeros((h+400,w+400),np.uint8);sg=PROF[.004];q=np.stack([(sg[...,0]-z0)*S+200,(yt-sg[...,1])*S+200],-1)
    # stitch
    from collections import defaultdict
    D=defaultdict(list);key=np.round(q*20).astype(int)
    for i,(a,b) in enumerate(key):D[tuple(a)].append((i,1));D[tuple(b)].append((i,0))
    used=np.zeros(len(q),bool);lps=[]
    for i in range(len(q)):
        if used[i]:continue
        used[i]=True;l=[q[i,0],q[i,1]];e=tuple(key[i,1])
        while True:
            nx=[(j,c) for j,c in D[e] if not used[j]]
            if not nx:break
            j,c=nx[0];used[j]=True;l.append(q[j,c]);e=tuple(key[j,c])
        lps.append(np.array(l))
    l=max(lps,key=len);cv2.fillPoly(o,[np.round(l*16).astype(np.int32)],1,shift=4);sk=o[200:-200,200:-200]>0
    bone=L['bone'].copy();can=L['can']
    nose=spoly(NOSE,Z,Y,S,z0,yt)
    db=sd(bone0:=L['bone']&(Y>.77),S);hd=sk|((db<.0062)&(Y>.79)&(Z<.05))|(cav:=L['cav'])
    ds=-sd(hd,S)                                    # depth under the skin
    front=(Z>.017)&~cav&~can&~L['vb']&((Y<.8225)|(Z>.070)|(Y>.83)&(Z>.03))
    old=~bone&~cav&~can&~L['vb']&~L['sp']&((Z>.020)|(Y>.80))&~((Z<.036)&(Z>.012)&(Y>.79)&(Y<.812));gap=(im.max(-1)<62)&sk&(Z>.0)&(Z<.021)&(Y<.79)&~can&~cav&~bone&~L['vb'];old|=gap
    im[old]=bg[old]
    m=old&hd
    n1=smn(h,w,(1.2*k,6*k),6);n2=smn(h,w,1.6*k,7)
    mu=rmp(np.clip(.40+.12*n1+.05*n2,0,.99),MUS,.8);fa=rmp(np.clip(.52+.16*n2,0,.99),FAT,.8);sn=rmp(np.clip(.66-.05*n2,0,.99),SKN,.7)
    sk=hd;im[m]=mu[m];j=m&(ds<.0052);im[j]=fa[j];j=m&(ds<.0026);im[j]=sn[j];j=m&(np.abs(ds-.0027)<.5/S);im[j]=(110,46,36)
    # bones of the face: forehead front, nasal bone, palate, jaw
    ex=spoly([(.080,.8250),(.0935,.8240),(.0985,.8150),(.1040,.8070),(.1130,.7955),(.1165,.7885),(.1120,.7950),(.1040,.8035),(.0950,.8052),(.0850,.8065),(.0760,.8090),(.0745,.8130),(.0770,.8180)],Z,Y,S,z0,yt)
    pal=spoly([(.0520,.7490),(.0560,.7502),(.0800,.7504),(.1020,.7512),(.1120,.7540),(.1165,.7530),(.1150,.7440),(.1090,.7440),(.1040,.7465),(.0900,.7472),(.0700,.7468),(.0560,.7466)],Z,Y,S,z0,yt,sq=True)
    jaw=spoly([(.1080,.7270),(.1125,.7240),(.1120,.7120),(.1130,.7010),(.1070,.6960),(.1010,.6985),(.1000,.7080),(.1040,.7200)],Z,Y,S,z0,yt,sq=True)
    mouth=spoly([(.0520,.7440),(.0700,.7452),(.0900,.7455),(.1030,.7448),(.1090,.7420),(.1110,.7350),(.1200,.7330),(.1300,.7325),(.1300,.7315),(.1200,.7312),(.1090,.7300),(.0800,.7300),(.0500,.7300)],Z,Y,S,z0,yt)&sk
    tng=spoly([(.0460,.7300),(.0540,.7400),(.0700,.7437),(.0880,.7435),(.1000,.7400),(.1060,.7330),(.1040,.7240),(.0960,.7150),(.0850,.7060),(.0650,.7000),(.0450,.7000),(.0370,.7120),(.0390,.7220)],Z,Y,S,z0,yt,sq=True)
    tu=spoly([(.1135,.7470),(.1185,.7450),(.1190,.7380),(.1165,.7310),(.1150,.7320),(.1135,.7400)],Z,Y,S,z0,yt,sq=True);tl=spoly([(.1080,.7245),(.1135,.7235),(.1150,.7310),(.1135,.7325),(.1095,.7300)],Z,Y,S,z0,yt,sq=True)
    sof=spoly([(.0540,.7502),(.0480,.7485),(.0400,.7405),(.0340,.7325),(.0322,.7250),(.0345,.7235),(.0380,.7300),(.0440,.7380),(.0540,.7462)],Z,Y,S,z0,yt)
    bone=(bone&~(nose&(Z>.040)))|(ex&~cav)|(hd&(ds>.0052)&(Y>.8165-.75*np.clip(Z-.088,0,.02))&(Z>.03)&~cav)
    fs=(cap(Z,Y,(.0925,.822),(.0965,.843),.0038,.0020)<0)&bone
    def ol(m_,c=(26,8,16),t=1):
        e=(cv2.dilate(m_.astype(np.uint8),np.ones((3,3)),iterations=t)>0)&~m_&sk&~cav;im[e]=c
    im[mouth]=(34,8,18);ol(mouth)
    d=sd(tng,S);v=np.clip(.52+.32*bevel(d,S,.010)+.07*smn(h,w,(2*k,5*k),21),0,.99);im[tng]=rmp(v,TNG,.8)[tng];ol(tng)
    d=sd(sof,S);v=np.clip(.55+.35*bevel(d,S,.004),0,.99);im[sof]=rmp(v,MUC,.8)[sof];ol(sof)
    def bn(m_,sp=.0014,seed_=2,edge_=True):
        d_=sd(m_,S);nz=smn(h,w,1.15*k,seed_);a=rmp(np.clip(.66+.30*bevel(d_,S,.0030)+.03*nz,0,.99),BON,.8);q=d_<-sp;s=rmp(np.clip(.66+.10*nz+.14*bevel(d_,S,.006)-.22*(nz<-1.5),0,.99),SPG,.8);a[q]=s[q];im[m_]=a[m_]
        if edge_:e=(d_>0)&(d_<1.25/S)&~cav&~can;im[e]=(22,10,14)
    fb=bone&(Z>.030)&(Y>.795);bn(bone);bn(pal&~nose,seed_=5);bn(jaw,seed_=6)
    for t_ in(tu,tl):d=sd(t_,S);im[t_]=rmp(np.clip(.72+.3*bevel(d,S,.003),0,.99),hx('6a5a58 a89890 d8ccc0 f2ece2 ffffff'),.7)[t_];ol(t_)
    for m_ in(fs,poly(SINUS,Z,Y,S,z0,yt)):im[m_]=rmp(np.clip(.4+.1*n2,0,.99),AIR,.8)[m_];e=m_&~(cv2.erode(m_.astype(np.uint8),np.ones((3,3)))>0);im[e]=(150,96,92)
    # nose: side wall with three shelves
    out=~sk;d=sd(nose&(sk|(Z>.118)),S);v=np.clip(.36+.05*smn(h,w,(4*k,2*k),31)-.10*np.clip((Y-.79)/.02,0,1)-.55*bevel(d,S,.005),0,.99);nm=nose&sk;im[nm]=rmp(v,MUC,.8)[nm]
    r_=nm&(d>-.0013);im[r_]=rmp(np.clip(.74+.25*bevel(d,S,.0013),0,.99),MUC,.7)[r_]
    ph=nm&(Z<.046)&(Y<.772);im[ph]=rmp(np.clip(.55+.10*n2+.0*Z,0,.99),AIR,.8)[ph];ph=ph&(d>-.0012);im[ph]=rmp(0*Z+.62,MUC,.7)[ph]
    for pts in([(.0540,.7990),(.0600,.8010),(.0690,.8000),(.0705,.7975),(.0640,.7955),(.0560,.7945),(.0530,.7965)],[(.0520,.7860),(.0600,.7905),(.0760,.7930),(.0900,.7900),(.0955,.7850),(.0930,.7800),(.0850,.7785),(.0720,.7800),(.0600,.7790),(.0530,.7810)],[(.0520,.7680),(.0600,.7715),(.0760,.7730),(.0950,.7710),(.1060,.7670),(.1085,.7620),(.1040,.7585),(.0900,.7580),(.0720,.7575),(.0580,.7590),(.0525,.7630)]):
        t_=spoly(pts,Z,Y,S,z0,yt)&nm;s_=np.roll(t_,int(.0022*S),0)&nm&~t_;im[s_]=rmp(0*Z+.10+.04*n2*0,MUC,.6)[s_];d=sd(t_,S);v=np.clip(.60+.42*bevel(d,S,.0060)+.04*smn(h,w,(1.*k,3*k),41),0,.99);im[t_]=rmp(v,MUC,.8)[t_];e=(d>0)&(d<1.2/S)&nm;im[e]=(58,14,32);g=t_&(d<-.0016)&(d>-.0026)&(np.gradient(gf(d,1.),axis=0)>0)&(smn(h,w,2.2*k,43)>.2)&(Y>np.mean([p_[1] for p_ in pts]));im[g]=(255,232,224)
    # inside of the nostril is skin with a few hairs
    ve=nm&((Z-.1165)+.35*(.770-Y)>0)&(Y<.7745);dn=sd(nose,S);im[ve]=rmp(np.clip(.30-.30*bevel(dn,S,.004)+.04*n2+18*(Y-.762),.08,.8),SKN,.7)[ve]
    rm=(hd&~nose&(sd(nose,S)<.0016)&(Z>.117)&(Y<.78));im[rm]=rmp(np.clip(.72+.05*n2,0,.99),SKN,.7)[rm]
    if S>2000:
        r=np.random.default_rng(4)
        for i in range(15):a=np.array([.1190+.0120*r.random(),.7620+.0095*r.random()]);b=a+[-.0010+.002*r.random(),-.0028];f=lambda q:tuple(int(c) for c in((q[0]-z0)*S,(yt-q[1])*S));cv2.line(im,f(a),f(b),(50,20,20),1)
    mo=nm&(ds<.0016)&(Z>.1215)&(Z<.1315);im[mo]=bg[mo];nm&=~mo
    # nostril open to the outside
    op=nose&~sk;
    e=(np.abs(ds)<1.1/S)&((Z>.02)|(Y>.80))&~nose&(~cav);im[e]=(24,8,14)
    x=~hd&((Z>.02)|(Y>.80))&~cav&~bone&~can&~L['vb'];im[x]=bg[x]
    # the tough sheet: lines the box all the way round
    dc=sd(cav,S);du=(dc>0)&(dc<=.0014)&(Y>.79)&(Z>-.12);A=dict(L);im[du]=rmp(np.clip(.62+.25*np.sin((Z+Y)*2600)*0+.10*n1+.15*(dc<.0006),0,.99),hx('5a3a4a 8c6070 b88c90 d8b8b0 f0dcd0 fff6ee'),.8)[du];e=(dc>.0014)&(dc<=.0014+1.1/S)&(Y>.79)&bone;im[e]=(70,30,44)
    crib=bone&(Z>.0545)&(Z<.0735)&(Y>.805)&(Y<.8125)&~du
    A.update(im=im,bone=bone|(pal&~nose)|jaw,nose=nose&sk,dura=du,sk=sk,crib=crib);
    c,f,q=CP.comp(A,0,0);g=np.zeros((h,w,3),np.uint8);A['pic']=c;A['fluid']=f&(Y<.92);A['brain']=q
    return {k_:A[k_] for k_ in('S','z0','yt','w','h','pic','fluid','brain','nose','dura','sk','crib','bone')}
if __name__=='__main__':
    for n in('n','o'):
        L=pickle.load(open(P+f'a/sec_{n}.pkl','rb'));A=face(L);pickle.dump(A,open(P+f'a/face_{n}.pkl','wb'));im=A['pic'].copy();im[A['fluid']]=(60,150,220)
        cv2.imwrite(P+f't/face_{n}.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
