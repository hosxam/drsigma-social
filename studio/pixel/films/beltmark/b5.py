"""eight people with the mark, the CT ring with her on the table, the surgeon under the light"""
from b2 import *
import ward as WM
from b3 import sheet_
from geo import loft
def crop_(r,y,s=1):
    k=(np.asarray(r[1])[r[0].faces][...,1].min(1)*s>y*s);return (trimesh.Trimesh(r[0].vertices,r[0].faces[k],process=False),)+tuple(r[1:])
def ppl(q):
    o=[];C=camera(0,5,76,(0,-.02,0));L=[((-1.5,1.6,2.2),2.8,.35),((1.4,.8,1.6),1.6,.2)]
    prs=[('w',CORL,SKY),('m','shirt','jean'),('w',SLAT,PC['yel']),('w',WINE,PC['teal']),('m','coral','scrub'),('w',EMER,PC['rose']),('m','x','x'),('w',PC['cream'],PC['navy'])]
    for i,(k,a,b) in enumerate(prs):
        P=dict(shL=(-2,0,-9-i%3),shR=(-2,0,9+i%3),elL=(-10,0,0),elR=(-10,0,0),neck=(0,(-1)**i*8,0))
        if k=='w':
            WHO['T']=dict(sk=(SKA,SKB)[i%2],hj=a,dr=b,sc=.93,sx=.80);R,P=woman('T',P,extra=False);R=[crop_(r,.172) if r[4]=='top' else r for r in R];f=(('fskin',dict(brow=.1)),);pt=('top','robe')
        else:
            P=dict(P,sc=1.,sx=.94,twL=0.,twR=0.,root=(0,0,0));R=man(P);c={1:EMER,4:PC['oran'],6:PC['grey']}[i];R=[crop_(r,.11,-1) if r[4]=='h_trou' else r for r in R];R=[r[:2]+((c if r[4]=='h_shirt' else PC['navy'] if r[4]=='h_trou' else r[2]),)+r[3:] for r in R];f=(('skin',dict(brow=.1)),);pt=('h_shirt',)
        d=draw(R,C,L,f,aon=4 if q else 14,w=66,h=150,look=dict(k0=(.40,.37,.28),k1=(.2,.22,.36)));o.append(pk(d,mk=markmap(d,P,hw=.030,parts=pt)));print('p',i,round(time.time()-t0),flush=True)
    return o
def gantry():
    a=np.linspace(0,2*np.pi,80,endpoint=False);sq=lambda r,p:(np.sign(np.cos(a))*np.abs(np.cos(a))**p*r,np.sign(np.sin(a))*np.abs(np.sin(a))**p*r);R=[]
    for r,z,p in((.42,-.40,1.),(.42,.30,1.),(.46,.38,1.),(.54,.42,.95),(.86,.40,.72),(.92,.34,.70),(.92,-.36,.70),(.86,-.42,.72),(.42,-.42,1.)):x,y=sq(r,p);R.append(np.stack([x,y+.05,np.full(80,z)],1))
    ring=[np.stack([sq(r,1.)[0],sq(r,1.)[1]+.05,np.full(80,z)],1) for r,z in((.455,.380),(.50,.408),(.52,.414),(.50,.42),(.455,.390))];return loft(R),loft(ring)
def ct(q):
    g,r=gantry();WM.BA=0;o=[];C=camera(-36,14,178,(.02,-.02,.55));PL=[((-1.6,2.2,2.4),2.8,.35),((.9,.6,1.4),1.5,.2)]
    st=[(g,None,COAT,'gloss','gan'),(r,None,EMER,'flatc','rin'),(rbox(-.20,.20,-.95,-.27,.75,1.6,.05,4),None,COAT,'gloss','ped'),(BX(-4,4,-1.0,-.95,-3,4),None,SLAT,'floor','floor'),(BX(-4,4,-1,3,-1.6,-1.5),None,BUTR,'wall','wall'),(BX(-4,4,-1,.0,-1.5,-1.48),None,EMER,'gloss','dado')]
    for z in((1.45,.62) if q else np.linspace(1.45,.62,6)):
        P=dict(sc=.95,sx=.80,twL=0.,twR=0.,rroot=(-90,0,0),root=(0,-.10,z),neck=(8,0,0),waist=(2,0,0),hipL=(0,0,-3),hipR=(0,0,3),shL=(0,0,-14),shR=(0,0,14),elL=(-6,0,0),elR=(-6,0,0))
        R=lyr(P);d=draw(st+[sheet_(R,z,-.20,.27),(rbox(-.24,.24,-.27,-.20,z-1.05,z+1.,.03,4),None,EMER,'gloss','tab')]+R,C,PL,(('fskin',dict(brow=-.2)),),aon=4 if q else 9);o.append(pk(d));print('ct',round(time.time()-t0),flush=True)
    return o
def surg(q):
    GL=hx('2a2420 4a4238 6c6252 8e826e b0a48c cabfa6 ded4be ece4d2 f6f0e4 fcfaf2 ffffff');P=dict(root=(0,0,0),rroot=(0,0,0),waist=(12,0,0),neck=(12,0,0),sc=.98,sx=.76,shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0))
    P=hold2(P,np.array([.085,.17,.34]),'L',(-.6,-.5,.55),(-.5,-.8,0),x0=(-40,0,0,-55,10,0,0));P=hold2(P,np.array([-.085,.17,.34]),'R',(.6,-.5,.55),(.5,-.8,0),x0=(-40,0,0,-55,-10,0,0))
    R=[(m,v,SLAT if n in('dslv','dtop','h_trou') else GL if n=='dhand' else CHAR if n=='dhij' else SKA if n=='dskin' else p,s,n) for m,v,p,s,n in doc(P)]
    R+=[(BX(-3,3,-2,3,-1.3,-1.2),None,SLAT,'wall','wall'),(grid(lambda u,v:(lp(-1.2,1.2,u),.02+.05*math.exp(-((u-.5)/.18)**2-((v-.4)/.3)**2)+.008*math.sin(u*40+v*9)-(.8*max(0,v-.72)),lp(.22,1.05,v)),120,50),None,EMER,'cloth','drape')]
    th=np.linspace(0,2*np.pi,40,endpoint=False);dome=loft([np.stack([r*np.sin(th),np.full(40,h),r*np.cos(th)],1) for r,h in((.02,.17),(.16,.15),(.27,.07),(.29,.0),(.26,-.005),(.01,-.004))]);T=rot(-34,0,-8);LC=(-.02,1.27,-.25);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@T.T+np.array(LC),m.faces,process=False)
    bl=cat(*[cyl((.17*math.sin(a),-.012,.17*math.cos(a)),(.17*math.sin(a),.0,.17*math.cos(a)),.052,24) for a in np.arange(6)*math.pi/3],cyl((0,-.012,0),(0,0,0),.055,24));R+=[(f(dome),None,COAT,'gloss','lamp'),(f(bl),None,COAT,'flatc','bulb'),(cyl((0,1.4,-.28),(.5,2.4,-.5),.025),None,COAT,'gloss','arm')]
    d=draw(R,camera(0,3,330,(0,.60,0)),[((.1,1.25,.75),1.1,.2),((-.5,.9,1.6),1.7,.45)],(('dskin',dict(brow=.05,gy=-.002,o=.8)),),aon=4 if q else 11);A=d['A'];x,y,z=A[...,0]+.006,A[...,1],A[...,2];sk=d['nm']=='dskin'
    m=sk&(z>.0)&(y<.744-2.4*x*x)&(y>.60);k=GL[np.clip((np.clip(d['v']*.95+.05*np.sin(y*900)*(np.abs(x)<.05),0,.99)*10),0,10).astype(int)];im=d['out'].copy();k=SLAT[np.clip((np.clip(d['v']*.95+.18+.05*np.sin(y*900)*(np.abs(x)<.05),0,.99)*10),0,10).astype(int)];im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(60,58,66)
    L0=np.clip(d['PL'][0]*1.5,0,1.3);off=np.clip(im*np.array([.24,.28,.42]),0,255);on=np.clip(im*(.42+.75*L0[...,None])*np.array([1.06,1.0,.92]),0,255);b=d['nm']=='bulb';on[b]=(255,250,226);off[b]=(70,80,104);return dict(off=off.astype(np.uint8),on=on.astype(np.uint8),out=on.astype(np.uint8),m=d['m'],mk=0*d['v'])
if __name__=='__main__':
    q='q' in sys.argv
    for n,f in(('ppl',ppl),('ct',ct),('surg',surg)):
        if n in sys.argv:
            o=f(q)
            if not q:save_(n,o)
            L=o if isinstance(o,list) else [o]
            if n=='ppl':
                for a in L:a['out']=np.where((a['mk']>.35)[...,None],MARK[2],a['out']).astype(np.uint8)
            sh(L if n!='ct' else [L[0],L[-1]],'b5_%s.png'%n,2 if n=='ppl' else 1.4)
