"""theatre: the surgeon (hijab, mask, gown, gloves) under the lamp, hands ready over a draped table"""
import sys
from bk_er import *
GW=hx('04161a 0a2a30 124048 1c5862 2a727c 3e8e96 5aaaae 80c4c4 a8dad6 ccecea f0fafa');GL=hx('2a2420 4a4238 6c6252 8e826e b0a48c cabfa6 ded4be ece4d2 f6f0e4 fcfaf2 ffffff');WL=hx('04080c 08121a 0e1e28 162c38 203c4a 2e5060 426878 5e8494 82a4b0 b0c8d0 e4f0f4')
def scene(k):
    P=dict(root=(0,0,0),rroot=(0,0,0),waist=(10+2*k,0,0),neck=(10+3*k,4*k,0),sc=.98,sx=.88,shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0))
    P=hold2(P,np.array([.085,.17+.02*k,.34]),'L',(-.6,-.5,.55),(-.5,-.8,0),x0=(-40,0,0,-55,10,0,0));P=hold2(P,np.array([-.085,.17-.02*k,.34]),'R',(.6,-.5,.55),(.5,-.8,0),x0=(-40,0,0,-55,-10,0,0))
    R=[(m,v,GW if n in('dslv','dtop','h_trou') else GL if n=='dhand' else GW*.86 if n=='dhij' else p,s,n) for m,v,p,s,n in doc(P)]
    R+=[(BX(-3,3,-2,3,-1.3,-1.2),None,WL,'wall','wall'),(grid(lambda u,v:(lp(-1.2,1.2,u),.02+.05*math.exp(-((u-.5)/.18)**2-((v-.4)/.3)**2)+.008*math.sin(u*40+v*9)-(.8*max(0,v-.72)),lp(.22,1.05,v)),120,50),None,GW,'cloth','drape')]
    th=np.linspace(0,2*np.pi,40,endpoint=False);dome=loft([np.stack([r*np.sin(th),np.full(40,h),r*np.cos(th)],1) for r,h in((.02,.17),(.16,.15),(.27,.07),(.29,.0),(.26,-.005),(.01,-.004))]);T=rot(-34,0,-8);f=lambda m,c:trimesh.Trimesh(np.asarray(m.vertices)@T.T+np.array(c),m.faces,process=False);LC=(-.02,1.27,-.25)
    bl=cat(*[cyl((.17*math.sin(a),-.012,.17*math.cos(a)),(.17*math.sin(a),.0,.17*math.cos(a)),.052,24) for a in np.arange(6)*math.pi/3],cyl((0,-.012,0),(0,0,0),.055,24));R+=[(f(dome,LC),None,PL_['linen'],'gloss','lamp'),(f(bl,LC),None,hx('fff0c0 fff6d8 fffbea ffffff ffffff'),'flatc','bulb'),(cyl((0,1.4,-.28),(.5,2.4,-.5),.025),None,PL_['linen'],'gloss','arm')];return R
CS=camera(0,3,330,(0,.60,0))
PLSG=[((.1,1.25,.75),1.1,.2),((-.5,.9,1.6),1.7,.45)]
def go(k,aon,e):
    d=render(scene(k),CS,aon=aon,aol=.3,edge=.02,pls=PLSG);paint(d,o=e,mouth=0.,brow=.25,who='fskin' if 'fskin' in d['names'] else 'dskin',bd=False,gy=-.002);nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0]+.006,A[...,1],A[...,2];sk=np.isin(nm[d['pid']],['dskin','fskin']);m=sk&(z>.0)&(y<.744-2.4*x*x)&(y>.60);q=GL[np.clip((np.clip(d['v']*.95+.05*np.sin(y*900)*(np.abs(x)<.05),0,.99)*10),0,10).astype(int)];d['ovm']|=m;d['ovc'][m]=q[m];ed=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);d['ovc'][ed]=(60,58,66);e_=d['e']
    a=pal_(d,.14+.60*d['v']+.30*np.minimum(d['PL'][0]*1.4,1))*(np.array((.30,.36,.46))+q8(np.minimum(d['PL'][0]*1.5,1.3))*np.array((.95,.88,.74))+q8(np.minimum(d['PL'][1],1.))*np.array((.22,.30,.40)));a[e_]=a[e_]*.1+np.array([4,5,10]);b=nm[d['pid']]=='bulb';a[b]=(255,250,226);return np.clip(a,0,255).astype(np.uint8)
if __name__=='__main__':
    q='q' in sys.argv;o=[go(k,4 if q else 11,1.) for k in((0,) if q else (0,.5,1.))];pickle.dump(o,open(AA+'surg.pkl','wb'));cv2.imwrite(TT+'surg.png',np.concatenate(o,1)[...,::-1])
