from q_geo import *
import sys
LQK=dict(open=0,pale=.75,lips=(84,84,112))
def sl(d):return {k:v for k,v in d.items() if k in('im','m','z','view')}
MTH=[1,.85,1,.55,1,.8,1,.35]
def loud(cm,n=8,w='cut'):
    L=TROL('tl')+LOUD;return [sl(ren(L,mix(SC,SC2,.5-.5*np.cos(2*np.pi*i/n)),cm,(-SX,0,0),k=.5+.5*np.sin(2*np.pi*i/n),wnd=w,mouth=MTH[i*8//n],brow=1,beard=True)) for i in range(n)]
def quiet(cm,n=4):return [sl(ren(TROL('tq')+QUIET,LQ,cm,(SX,0,0),k=1.2*i/(n-1),**LQK)) for i in range(n)]
def rooms(cm,A):
    o=[]
    for a in A:doors(a);d=roomfx(ren(ROOM,None,cm));o.append(dict(sl(d),out=d['out']))
    return o
def run(i,n):
    a=np.sin(2*np.pi*i/n)*34;return dict(root=(0,FL+.90-.02*abs(np.cos(2*np.pi*i/n)),-1.36),rroot=(0,-90,0),waist=(14,0,0),neck=(-4,0,0),hipL=(-a-8,0,0),hipR=(a-8,0,0),knL=(max(8,a*1.5+20),0,0),knR=(max(8,-a*1.5+20),0,0),shL=(a,0,-14),shR=(-a,0,14),elL=(-70,0,0),elR=(-70,0,0))
def bust(L,beard,w=380,h=600,s=1100,cy=.68,shirt=None):
    d=sprite([q for q in L if q[0] in('h_skinc','h_hair','h_shirt')],w=w,h=h,ext=h/s,cen=(0,cy,0.),yaw=0,pitch=0,aon=28,aol=.03);X=d['P'];nm=np.array(d['names']+['']);x,y,z=X[...,0],X[...,1],X[...,2];sk=nm[d['pid']]=='h_skinc';im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.4,.55));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.5+12,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.5).astype(np.uint8)
    ax=np.abs(x);b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.788,.814])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0125)**2)<1;b=np.where(lip,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b);b=np.where((y<.717)&(y>.708)&(ax>.012)&(ax<.024),b*.75,b)
    hn=gaussian_filter(r.standard_normal(hr.shape),(1.3,.5));hn/=hn.std();pal=hx('0c080a 160e10 241618 36221e 4c322a 664639');bb=np.tile(B8,(80,50))[:h,:w];v=.30+.16*hn+.12*(d['im'].mean(-1)/255)
    k=sk&(z>-.01)&(b>.06)&((hn*.24+.5)<b*(.93 if beard else .36))
    if beard:im[k]=pal[np.clip((v*6+bb*.8).astype(int),0,5)][k]
    else:im[k]=(im[k]*.72).astype(np.uint8)
    return {k:v for k,v in d.items() if k!='pix'}
B=dict(rH=lambda:rooms(CH,(0,30,60,85)),rW=lambda:rooms(CW,(0,)),rC=lambda:rooms(CC,(0,)),rT=lambda:rooms(CT,(0,)),
 lH=lambda:loud(CH),qH=lambda:quiet(CH),lW=lambda:loud(CW),lD=lambda:loud(CW,8,'dress'),qW=lambda:quiet(CW),qC=lambda:quiet(CC,5),
 tT=lambda:loud(CT,4),tP=lambda:[sl(ren(TROL('tl')+[(a,b,P_l['kha'] if a=='h_trou' else P_l['sheet'] if a=='h_shirt' else c,e) for a,b,c,e in LOUD],SC,CT,(-SX,0,0),wnd='pour'))],
 mR=lambda:[sl(ren(MED(),run(i,8),CW)) for i in range(8)],
 mL=lambda:[[sl(ren(MED(),P,CW)) for P in(p,q)] for p,q in((LEAN(-SX,-1.20,0,22,-62,-14),LEAN(-SX,-1.20,0,25,-66,-10)),(LEAN(.03,-.42,-90,26,-62,-20),LEAN(.03,-.42,-88,30,-64,-26)),(LEAN(-.93,-.30,90,26,-62,-20),LEAN(-.93,-.30,86,29,-66,-20)))],
 mQ=lambda:[[sl(ren(MED(),P,CW)) for P in(p,q)] for p,q in((HOLD(SX),HOLD(SX,w=45.5)),(LEAN(-.03,-.58,90,30,-64,-20),LEAN(-.03,-.58,88,33,-66,-22)))],
 mC=lambda:[sl(ren(MED(),P,CC)) for P in(HOLD(SX),HOLD(SX,w=45))],
 bL=lambda:bust(LOUD,True),bQ=lambda:bust(QUIET,False))
if __name__=='__main__':
    for n in(sys.argv[1:] or B):dump(n,B[n]())
