"""three jobs on three pegs (taxi cap, shop apron, dusty hard hat) and a cold ashtray"""
import sys
from eng import *
q='q' in sys.argv;aon=4 if q else 11
TEALW=hx('08181e 0e262e 163842 204c58 2c626e 3c7a86 52949e 70aeb4 98c8ca c4e0de eef8f4');WOODP=hx('1a0a08 32160e 4e2616 6c3a20 8c522e a86c40 c28a5a d8a87a eac6a0 f8e2c6 fff6e8')
GRN_=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0');PAPR=hx('5a5668 7c788a 9c98a8 bab6c2 d2ced6 e4e0e4 f0ecec f8f6f2 ffffff ffffff ffffff');TANF=hx('5a2c0c 7e4414 a4621e c4822e dca048 ecbc68 f6d490 fce8bc fff6e0 ffffff ffffff')
def pegs():
    P=[(BX(-2.4,2.4,-1.2,1.2,-.20,-.14),None,TEALW,'wall','wall'),(cat(*[BX(x-.006,x+.006,-1.2,1.2,-.142,-.132) for x in np.arange(-2.4,2.4,.24)]),None,TEALW*.6,'x','groove'),(rbox(-1.45,1.45,.40,.54,-.15,-.09,.012,3),None,WOODP,'wood3','rail')]
    for x in(-.90,0,.90):P.append((cat(cyl((x,.46,-.10),(x,.48,.06),.022,18),ball((x,.482,.07),(.034,.034,.026))),None,CHROM,'gloss','peg'))
    # cap: soft crown, band, shiny peak
    c=lathe([(.001,.150),(.10,.148),(.185,.128),(.205,.098),(.185,.066),(.150,.050),(.146,.0),(.12,0)],56);R=rot(30,0,0);t=lambda m,d:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(d),m.faces,process=False)
    P.append((t(c,(-.90,.40,.10)),None,VESTN,'cloth','cap'));P.append((t(lathe([(.153,.052),(.153,.012)],56),(-.90,.40,.10)),None,AMBL,'cloth','band'))
    pk=grid(lambda u,v:((.148+.10*v*math.sin(math.pi*u)**.6)*math.cos(math.pi*(1-u)),.006-.045*v*math.sin(math.pi*u),(.148+.10*v*math.sin(math.pi*u)**.6)*math.sin(math.pi*(1-u))),60,14);P.append((t(pk,(-.90,.40,.10)),None,BOOTS,'gloss','peak'))
    # apron
    def ap(u,v):
        w=np.interp(v,[0,.28,.40,1],[.10,.13,.24,.27]);x=(2*u-1)*w;return (x,.40-.86*v,-.03+.030*np.sin(u*22+v*2)*(.25+v)+.05*(1-(2*u-1)**2)+.02*v)
    P.append((grid(ap,90,110),None,GRN_,'cloth','apron'));P.append((grid(lambda u,v:((2*u-1)*.13,-.10-.17*v+.012*(2*u-1)**2,.055+.02*(1-(2*u-1)**2)+.012*np.sin(u*20)),30,30),None,GRN_*1.15,'cloth','pocket'))
    lo=[np.array([.10*math.cos(a)*1.,.40+.095*math.sin(a),.01+.045*math.sin(a)]) for a in np.linspace(0,math.pi,24)];P.append((cat(*[cyl(p,r,.010,8) for p,r in zip(lo,lo[1:])]),None,GRN_,'cloth','strap'))
    # hard hat hung by its rim, brim toward us
    m=RAW['h_helm'];v=(np.asarray(m.vertices)-np.array([0,.838,-.008]))*1.75;v=v@rot(38,0,0).T+np.array([.90,.32,.09]);P.append((trimesh.Trimesh(v,m.faces,process=False),(np.asarray(m.vertices)-np.array([0,.838,-.008]))*1.75,HELM,'gloss','helm'));return P
def ash():
    P=[(BX(-1,1,-.05,0,-1,1),None,TEALW,'wall','table')];P.append((lathe([(.001,.012),(.17,.014),(.205,.030),(.225,.075),(.250,.075),(.262,.055),(.245,.004),(.001,.001)],80),None,CHROM,'gloss','tray'))
    P.append((ball((.02,.014,.02),(.13,.016,.11)),None,BOOTS*1.0,'wall','ashes'));d=np.array([.86,.0,.5]);d/=np.linalg.norm(d)
    a=np.array([-.12,.034,-.05]);b=a+d*.20+[0,.055,0];c=b+d*.115+[0,.028,0];P.append((cyl(a,b,.022,24),None,PAPR,'x','cig'));P.append((cyl(b,c,.0225,24),None,TANF,'x','filt'));P.append((ball(a,(.025,.022,.025)),None,BOOTS*1.2,'wall','tip'));return P
PLS=[((-1.6,1.9,1.9),2.6,.2),((1.8,.2,1.6),1.8,.3)]
C1=camera(0,4,300,(0,.17,0));a=shot2(pegs(),C1,PLS,aon,w=860,h=520,edge=.012,W_=((1.05,.88,.62),(.42,.46,.60),(.8,.5,.4)));print(time.time()-t0,flush=True)
C2=camera(-10,38,620,(.02,.03,0));b=shot2(ash(),C2,PLS,aon,edge=.008,aol=.15);print(time.time()-t0,flush=True)
A=a['A'];h=a['pn']=='helm';pickle.dump(dict(peg=keep(a,('im','m','pn','A','v')),ash=keep(b),pt={k:proj(C1,np.array([p]),860,520)[0,:2] for k,p in dict(cap=(-.9,.42,.1),apron=(0,.0,.05),helm=(.9,.38,.1)).items()},tip=proj(C2,np.array([[-.12,.05,-.05]]))[0,:2]),open(AA+'props.pkl','wb'));strip_([keep(a),keep(b)],'props.png')
