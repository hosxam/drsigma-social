"""top of the dashboard at night: a painkiller box and blister strips that pile up, week after week"""
import sys
from bk_taxi import *
CD=camera(-18,38,620,(0,.02,.0));FOIL=hx('1c222c 303a48 4a5768 687789 8898aa a8b6c4 c4d0d8 dce6ea f0f6f8 ffffff ffffff');BOXP=hx('2a2620 4a443a 6c6456 8e8574 b0a692 cec5b0 e2dac8 f0eadc f8f4ea ffffff ffffff')
def strip(used,x,z,a,y=0.,seed=0):
    R=rot(0,a,0);t=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([x,y,z]),m.faces,process=False);A=[];B=[];C=[]
    A.append(t(rbox(-.074,.074,.0,.0035,-.034,.034,.0015,2)))
    for i in range(5):
        for j in(-1,1):
            c=(-.056+i*.028,.0035,j*.0155);u=(i*2+(j>0))<used
            if u:C.append(t(cyl(c,(c[0],c[1]+.0012,c[2]),.0085,16)))
            else:B.append(t(ball(c,(.0098,.0062,.0098))))
    o=[(cat(*A),None,FOIL,'gloss','foil')]
    if B:o.append((cat(*B),None,Q['white'],'gloss','pill'))
    if C:o.append((cat(*C),None,BLK,'x','hole'))
    return o
def scene(n):
    P=[(grid(lambda u,v:(lp(-.6,.6,u),-.012*(v>.9)-.25*max(0,v-.82)-.02*abs(2*u-1)**4,lp(-.75,.45,v)),120,90),None,VIN,'cloth','top')]
    P.append((rbox(-.105,.075,.0,.098,-.13,-.085,.003,2),None,BOXP,'x','box'))
    S=[(10,.125,.075,24,.0),(10,.02,.12,-14,.0),(10,-.10,.10,38,.0),(10,.10,.13,-52,.006),(10,-.03,.055,8,.007),(10,-.13,.17,-24,.003),(10,.17,.0,70,.004)]
    for u,x,z,a,y in S[:n]:P+=strip(u,x,z,a,y)
    P+=strip((2,3,5,7,9,10,10,10)[n],-.015,.02,-6,.016)
    return P
BC_=[(-.105,.098,-.085),(.075,.098,-.085),(.075,.0,-.085),(-.105,.0,-.085)]
def label_():
    a=np.zeros((98*2,180*2,3),np.uint8);a[:]=(244,240,228);a[120:196]=(196,78,30);a[112:120]=(250,190,80);txt(a,(180,34),'IBUPROFEN',VT(48),(40,26,50),'mm');cv2.line(a,(60,58),(300,58),(196,78,30),3);txt(a,(180,86),'TABLETS',VT(32),(90,76,96),'mm');txt(a,(180,156),'PAIN RELIEF',VT(48),(255,246,226),'mm');return a
def go(n,aon):
    import kit
    d=render(scene(n),CD,aon=aon,aol=.08,edge=.004,pls=[((-.3,.6,.5),.8,.25),((.6,.35,-.1),.5,.2)]);e=d['e'];o={}
    nm=np.array(d['names']+['']);A=cv2.getPerspectiveTransform(np.float32([(0,0),(360,0),(360,196),(0,196)]),proj(CD,np.array(BC_))[:,:2].astype(np.float32));w=cv2.warpPerspective(LAB,A,(300,520),flags=0);k=(nm[d['pid']]=='box')&(np.abs(d['X'][...,2]+.085)<.002)&w.any(-1)
    d['ovm']=k;d['ovc']=w.astype(float)*(np.clip(.55+.6*d['v'],0,1.05))[...,None]
    for m_,L,c,amb in(('f',d['PL'][0]*1.4,(.46,.54,.80),(.28,.32,.48)),('s',d['PL'][1]*1.5,(1.25,.78,.34),(0,0,0))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,4,8]);a[~d['m']]=0;o[m_]=np.clip(a,0,255).astype(np.uint8)
    o['m']=d['m'];return o
if __name__=='__main__':
    from kit import txt,VT
    os.chdir('/home/claude/px');LAB=label_();os.chdir('/home/claude/px/mesh');q='q' in sys.argv;o=[go(n,4 if q else 12) for n in((0,3,7) if q else range(8))];pickle.dump(o,open(AA+'dash.pkl','wb'));cv2.imwrite(TT+'dash.png',np.concatenate([np.clip(z['f'].astype(int)+z['s']*.7,0,255).astype(np.uint8) for z in o[::3 if not q else 1]],1)[...,::-1])
