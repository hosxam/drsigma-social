"""his lower leg on the bed at night: rolled trouser, sheet, rail. five steps of the jerk. rest coordinates kept so the patch, blisters and pen line are painted live"""
import time;t0=time.time()
from rr import *
import leg0 as LG
TT='/home/claude/px/vid/carpetfire/t/';AA='/home/claude/px/vid/carpetfire/a/'
SK=LG.SK0;RSK=np.asarray(SK.vertices,float)
W3=lambda v:np.stack([v[:,1],v[:,2],v[:,0]],1)          # supine: head to the right, his left side towards us
BEDY=-.128
def sect(y):v=RSK[np.abs(RSK[:,1]-y)<.012];return v[:,0].min(),v[:,0].max(),v[:,2].min(),v[:,2].max()
def trouser(y1=-.415,off=.013):
    ys=np.linspace(-.12,y1,70);E=np.array([sect(max(-.75,min(y,-.33))) for y in ys]);E=gaussian_filter(E,(3,0),mode='nearest');th=np.linspace(0,2*np.pi,90,endpoint=False);R=[]
    for y,(a,b,c,d) in zip(ys,E):
        g=off+.018*np.clip((y+.33)/.2,0,1);w=.0030*np.sin(y*150+2.4*np.sin(th+1))+.0026*np.sin(y*73+th*3)+.002*np.sin(th*7+y*40);R.append(np.stack([(a+b)/2+((b-a)/2+g+w)*np.sin(th),np.full(90,y),(c+d)/2+((d-c)/2+g+w)*np.cos(th)],1))
    # the rolled cuff: three flat turns
    a,b,c,d=E[-1]
    for o,dy in((.016,.000),(.024,-.002),(.027,.012),(.027,.030),(.0235,.041),(.029,.043),(.031,.052),(.030,.066),(.024,.074),(.015,.072)):
        w=.0022*np.sin(th*5+dy*60)+.0016*np.sin(th*11+1);R.append(np.stack([(a+b)/2+((b-a)/2+o+w)*np.sin(th),np.full(90,y1+dy)+.0025*np.sin(th*3),(c+d)/2+((d-c)/2+o+w)*np.cos(th)],1))
    return loft(R)
TR=trouser()
def sheetm():
    V=RSK
    def f(u,v):
        x=lp(-1.7,.5,u);z=lp(-.24,.80,v);return (x,BEDY,z)
    m=grid(f,170,110);v=np.asarray(m.vertices).copy();x,z=v[:,0],v[:,2]
    d=np.exp(-((z-.17)/.075)**2)*np.clip((x+1.0)/.12,0,1);v[:,1]+=-.012*d+.006*np.sin(x*17+z*9)*np.exp(-((z-.05)/.10)**2)+.008*np.exp(-((z-.29+.02*np.sin(x*9))/.022)**2)*np.clip(np.sin(x*5+1),0,1)+.010*np.exp(-((z-.40+.05*x+.02*np.sin(x*8))/.016)**2)+.010*np.exp(-((z-.27-.25*(x+.55)+.015*np.sin(x*13))/.014)**2)*np.clip((x+.8)/.2,0,1)+.009*np.exp(-((z-.50+.35*(x+.6))/.016)**2);e=np.clip((-.17-z)/.07,0,1);v[:,1]-=.06*e*e;return trimesh.Trimesh(v,m.faces,process=False)
def rail():
    z=-.33;P=[cyl((-1.5,.24,z),(.5,.24,z),.020,20),cyl((-1.5,-.17,z),(.5,-.17,z),.016,16)]
    for x in np.arange(-1.42,.5,.155):P.append(cyl((x,.24,z),(x,-.17,z),.0105,14))
    return cat(*P)
def back():
    return [(BX(-3,2,-.95,-.90,-2.6,1.),None,C_['floor'],'floor','floor'),(BX(-3,2,-.9,2.4,-2.7,-2.6),None,C_['wall'],'wall','wall')]
HEEL=np.array([-.84,BEDY,.2])
def jerk(k):
    """heel drags up the bed, the knee shoots up"""
    a=np.radians(17*k);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1.]])
    return lambda v:(W3(np.asarray(v,float))-HEEL)@R.T+HEEL+np.array([.045*k,.004*k,-.012*k])
def camr(yaw,pitch,roll,ppm,cen):return dict(R=nview(yaw,pitch,roll),c=np.array(cen,float),ppm=ppm)
CAM=camr(-22,34,52,735,(-.655,-.060,.17))
PLL=[((-.9,.95,.75),1.25,.15),((.9,1.3,1.1),1.7,.2)]       # reading lamp near the foot, window later
def parts(k=0.,skin='skA',tr='trou',sheet=True):
    f=jerk(k);P=[(trimesh.Trimesh(f(RSK),SK.faces,process=False),RSK,C_[skin],'leg','leg'),(trimesh.Trimesh(f(TR.vertices),TR.faces,process=False),np.asarray(TR.vertices),C_[tr],'cloth','trou')]
    if sheet:P+=[(sheetm(),None,C_['sheet'],'sheet','sheet'),(rail(),None,C_['rail'],'gloss','rail')]+back()
    return P
def two(d,amb=(.37,.44,.70),lamp=(.90,.68,.42),dawn=(1.02,.72,.46)):
    """night copy and dawn copy"""
    e=d['e'];o={}
    for n,i,c,am,g in(('n',0,lamp,amb,1.5),('d',1,dawn,(.50,.47,.60),1.4)):
        L=np.minimum(d['PL'][i]*g,1.25);a=pal_(d,.06+.66*d['v']+.17*np.minimum(L,1))*(np.array(am)+q8(L)*np.array(c));a[e]=a[e]*.1+np.array([8,6,16]);o[n]=np.clip(a,0,255).astype(np.uint8)
    return o
if __name__=='__main__':
    A=sys.argv[1:];ao=5 if 'q' in A else 14
    # patch centre: the skin point under a chosen pixel
    out={}
    def do(k,skin,tr):
        d=render(parts(k,skin,tr),CAM,aon=ao,aol=.12,edge=.010,pls=PLL);o=two(d);p=np.array(d['names']+[''])[d['pid']];o['leg']=p=='leg';o['A']=d['A'].astype(np.float32);o['v']=d['v'].astype(np.float32);print(k,round(time.time()-t0,1),flush=True);return o
    out['A']=[do(k,'skA','trou') for k in((0,.5,1.) if 'q' in A else (0,.2,.45,.75,1.))]
    out['B']=[do(0,'skB','trou2')] if 'q' not in A else []
    pickle.dump(out,open(AA+('leg_q' if 'q' in A else 'leg')+'.pkl','wb'));show([(o['n'],None) for o in out['A']+out['B']]+[(out['A'][0]['d'],None)],TT+'leg.png',1.5 if 'q' in A else 1)
