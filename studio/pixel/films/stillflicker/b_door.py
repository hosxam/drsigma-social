"""two doors: the picture of the neck of the womb (double door, shut or opening) and the lit way into the hospital at night, with her walking in"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
from pset import *
from b_room import G_,SK1,bib2
HERE='/home/claude/px/vid/stillflicker/'
ROSE=hx('38182c 5c2c44 82465c a66476 c4848e dca6a8 ecc6c0 f8e2d8 fff6f0 ffffff');GLOW=hx('b0601c d88a30 f0b050 fccc74 ffe09a fff0c4 fffae6 ffffff');DOOR=hx('081c2c 0e2e42 16445a 205c72 30788c 4896a4 6cb4ba 9cd0d0 cce8e4 f4fcfa')
def leaf(s,a,hw=.525,y0=-.93,y1=1.0):
    x0,x1=(-hw,-.002) if s<0 else (.002,hw);P=[rbox(x0,x1,y0,y1,-.03,.03,.010,2)];g=[]
    for a0,b0 in((y0+.10,y0+.72),(y0+.84,y1-.12)):
        g+=[rbox(x0+.08,x1-.08,a0,b0,.024,.036,.004,1)];P+=[rbox(x0+.125,x1-.125,a0+.045,b0-.045,.03,.052,.012,2)]
    h=[cyl((-s*-.075,y0+.86,.035),(-s*-.075,y0+1.12,.035),.0001)];hx_=s*.075;h=[cyl((hx_,-.06,.075),(hx_,.20,.075),.016),cyl((hx_,-.05,.03),(hx_,-.05,.075),.011),cyl((hx_,.19,.03),(hx_,.19,.075),.011)]
    R0=rot(0,s*a,0);j=np.array([s*.52,0,-.03]);f=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-j)@R0.T+j,m.faces,process=False);return f(cat(*P)),f(cat(*g)),f(cat(*h))
def doors(a):
    hw=.52;y0,y1=-.92,.98;W_=3.;P=[(cat(BX(-W_,-hw-.02,-2,3,-.16,-.02),BX(hw+.02,W_,-2,3,-.16,-.02),BX(-hw-.02,hw+.02,y1+.02,3,-.16,-.02)),None,ROSE,'wall','wall')]
    P.append((cat(rbox(-hw-.11,-hw-.01,y0,y1+.10,-.06,.05,.012,3),rbox(hw+.01,hw+.11,y0,y1+.10,-.06,.05,.012,3),rbox(-hw-.13,hw+.13,y1+.01,y1+.13,-.06,.07,.012,3)),None,CX2,'x','frame'))
    P.append((BX(-W_,W_,-1.4,y0,-3,2),None,G_['floor'],'floor','floor'));P.append((BX(-2,2,-2,3,-2.4,-2.38),None,hx('0c0814 140e20 1e162e 2a203e 382c50 483a62'),'wall','dark'))
    for s in(-1,1):
        b,g,h=leaf(s,a);P+=[(b,None,DOOR,'wood','leaf'),(g,None,G_['blk'],'x','groove'),(h,None,PC['yel'],'gloss','handle')]
    return P
CX2=hx('3a2430 5a3c44 7e5c5c a07e76 bea090 d6bca8 e8d4be f4e6d4 fcf4e8 ffffff')
CDR=camera(0,2,196,(0,.06,0))
def shade_(d,M=((.62,.60,.70),(.50,.42,.34),(.9,.6,.3)),hot='glow'):
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.14+.66*d['v']+.2*np.minimum(L0,1)+.14*L1)*(np.array(M[0])+q8(L0)*np.array(M[1])+q8(L1)*np.array(M[2]));a[e]=a[e]*.12+np.array([10,6,16]);nm=np.array(d['names']+['']);p=nm[d['pid']];k=np.isin(p,[hot,'pane','sign']);a[k]=pal_(d,.40+.42*d['v'])[k];return np.clip(a,0,255).astype(np.uint8)
# ---------------------------------------------- hospital entrance at night
NW=hx('0c0e22 141832 1e2444 2a3258 3a446e 4e5a86 6876a0 8896ba acb8d2 d0d8e6 f0f4f8')
def entrance():
    P=[(BX(-5,5,-.96,-.92,-3,4),None,G_['floor'],'floor','floor'),(cat(BX(-5,-.86,-.92,4,-1.3,-1.),BX(.86,5,-.92,4,-1.3,-1.),BX(-.86,.86,1.02,4,-1.3,-1.)),None,NW,'brick','wall')]
    P.append((BX(-2.4,2.4,-2,2,-3.0,-2.98),None,hx('5a2c10 8a4a1c b8702c d8923e ecb258 f6cc7c fce2a4 fff2cc'),'wall','glow'));P.append((cat(rbox(-1.35,1.35,1.06,1.24,-1.05,-.30,.02,3),BX(-.90,-.84,-.92,1.04,-1.04,-.94),BX(.84,.90,-.92,1.04,-1.04,-.94),BX(-.90,.90,.98,1.04,-1.04,-.94)),None,G_['mach'],'x','canopy'))
    P.append((cat(rbox(-1.3,-.12,-.92,-.12,-2.7,-2.3,.02,3)),None,DOOR,'wood3','desk'));P.append((rbox(.20,.62,.10,.70,-2.97,-2.93,.01,2),None,G_['blank'],'x','pict'));P.append((cat(*[ball((.52+.10*math.sin(i*2.4),-.40+.07*i,-2.5),(.10,.10,.08)) for i in range(7)]),None,G_['leaf'],'x','bush'));P.append((cat(cyl((.52,-.92,-2.5),(.52,-.55,-2.5),.10)),None,G_['ter'],'x','pot'))
    for s in(-1,1):        # glass leaves slid apart
        x0,x1=(s*.84,s*.42);x0,x1=min(x0,x1),max(x0,x1);P.append((cat(BX(x0,x0+.03,-.92,.98,-1.0,-.97),BX(x1-.03,x1,-.92,.98,-1.0,-.97),BX(x0,x1,-.92,-.82,-1.0,-.97),BX(x0,x1,.92,.98,-1.0,-.97),BX(x0,x1,.02,.05,-1.0,-.97)),None,G_['blk'],'x','dfr'))
        for w in(1.35,2.35):P.append((BX(s*w-.28,s*w+.28,-.10,.72,-1.0,-.99),None,PC['yel'] if w>2 else NW,'flatc','pane' if w>2 else 'pdark'));P.append((cat(BX(s*w-.31,s*w-.28,-.13,.75,-1.0,-.96),BX(s*w+.28,s*w+.31,-.13,.75,-1.0,-.96),BX(s*w-.31,s*w+.31,-.13,-.10,-1.0,-.94),BX(s*w-.31,s*w+.31,.72,.75,-1.0,-.96),BX(s*w-.01,s*w+.01,-.1,.72,-1.0,-.97)),None,G_['mach'],'x','wfr'))
        # planters
        P.append((rbox(s*1.12-.17,s*1.12+.17,-.92,-.62,-.92,-.58,.02,3),None,G_['ter'],'x','pot'));r=np.random.default_rng(4+s);P.append((cat(*[ball((s*1.12+r.uniform(-.14,.14),-.50+r.uniform(-.08,.24),-.75+r.uniform(-.12,.12)),(.10,.09,.10)) for _ in range(12)]),None,G_['leaf'],'x','bush'))
    P.append((rbox(-.80,.80,1.32,1.62,-1.0,-.90,.02,3),None,hx('0a4038 0e5a4e 147868 1e9682 34b49a 62ceb4 9ce4d0 d4f6ea ffffff'),'flatc','sign'));P.append((BX(-.42,.42,-.92,-.915,-2.9,2.6),None,G_['ter'],'rug','mat'));return P
CEN=camera(0,7,150,(0,.42,0))
if __name__=='__main__':
    q='q' in sys.argv;n=4 if q else 12;o={};pl=[((-1.8,2.2,2.6),2.8,.35),((0,.4,-1.5),1.5,.10)]
    o['door']=[]
    for a in((0,30,62) if q else (0,8,18,30,42,54,64)):o['door'].append(shade_(render(doors(a),CDR,aon=n,aol=.3,edge=.02,pls=pl)));print(a,time.time()-t0,flush=True)
    pe=[((-1.8,2.6,2.6),2.4,.35),((0,.5,-.9),1.5,.25)];d=render(entrance(),CEN,aon=n,aol=.3,edge=.02,pls=pe);o['ent']=shade_(d,((.42,.46,.74),(.26,.28,.42),(1.1,.72,.34)));o['sign']=[tuple(proj(CEN,np.array([(x,y,-.9)]))[0,:2]) for x,y in((-.8,1.62),(.8,1.32))]
    WHO['W']=dict(sk=SK1,hj=G_['scarf'],dr=G_['dress'],sc=.95,sx=.80);CWK=camera(0,7,190,(0,-.02,0));o['walk']=[]
    for ph in((0,) if q else np.arange(6)/6.):
        P=base('W',root=(0,0,0),rroot=(0,180,0),neck=(6,0,0),shL=(8*math.sin(6.28*ph),0,-8),shR=(-8*math.sin(6.28*ph),0,8),elL=(-14,0,0),elR=(-14,0,0));R,_=woman('W',P,ph=ph,amp=.7,extra=False);R=[(lambda m,v:(trimesh.Trimesh(m.vertices,m.faces[np.asarray(v)[np.asarray(m.faces)].mean(1)[:,1]>.27],process=False),v)+r[2:])(r[0],r[1]) if r[4]=='top' else r for r in R]+[(lambda b:(trimesh.Trimesh(np.asarray(b[0].vertices)*np.array([1.06,1,1])+np.array([0,.0,.055]),b[0].faces,process=False),)+b[1:])(bib2(P,G_['scarf']))];d=render(R,CWK,w=160,h=400,aon=n,aol=.3,edge=.02,pls=[((-1.5,2,2.4),2.4,.35),((0,.5,-1.3),1.5,.3)]);a=shade_(d,((.60,.52,.66),(.34,.28,.34),(1.1,.72,.34)));o['walk'].append((a,d['m']));print('w',ph,time.time()-t0,flush=True)
    if not q:pickle.dump(o,open(A_+'door.pkl','wb'))
    r=o['door'][::3 if not q else 1]+[o['ent']];w=np.full((520,160,3),90,np.uint8);w[60:460][o['walk'][0][1]]=o['walk'][0][0][o['walk'][0][1]];cv2.imwrite(HERE+'t/door.png',cv2.resize(np.concatenate(r+[w],1),None,fx=1.3,fy=1.3,interpolation=0)[...,::-1])
