"""the living room and the hook staging"""
from ppl import *
SY=-.47                      # seat top
RC=camera(-13,21,131,(.0,-.05,-.45))
def sofaL(z=-.80):
    q=lambda *a:rbox(*a);P=[]
    P.append((cat(q(-.98,-.33,SY-.15,SY,z-.10,z+.44,.05,5),q(-.32,.33,SY-.15,SY,z-.10,z+.44,.05,5),q(.34,.98,SY-.15,SY,z-.10,z+.44,.05,5)),None,Q['plumS'],'cloth','seat'))
    P.append((cat(q(-.98,-.33,SY-.03,SY+.50,z-.26,z-.05,.08,5),q(-.32,.33,SY-.03,SY+.50,z-.26,z-.05,.08,5),q(.34,.98,SY-.03,SY+.50,z-.26,z-.05,.08,5)),None,Q['plumS'],'cloth','back'))
    P.append((cat(q(-1.16,-.96,FL+.08,SY+.22,z-.26,z+.46,.08,5),q(.96,1.16,FL+.08,SY+.22,z-.26,z+.46,.08,5),q(-1.0,1.0,FL+.08,SY-.10,z-.22,z+.40,.03,4),q(-1.0,1.0,FL+.08,SY+.30,z-.24,z-.12,.03,4)),None,Q['plumS'],'cloth','arm'))
    P.append((cat(*[cyl((x,FL,zz),(x,FL+.1,zz),.028) for x in(-1.04,1.04) for zz in(z-.16,z+.36)]),None,Q['wood'],'wood','sl'));return P
def room():
    P=[(BX(-3,3,FL-.09,FL,ZB-.2,3.5),None,Q['wood'],'x','floor'),(BX(-3,3,-.42,2.6,ZB-.09,ZB),None,Q['apr'],'wall','paper'),(BX(-3,3,FL,-.42,ZB-.09,ZB+.012),None,Q['mint'],'wall','dado'),(cat(BX(-3,3,-.45,-.40,ZB,ZB+.03),BX(-3,3,FL,FL+.10,ZB,ZB+.03)),None,Q['cream'],'x','rail')]
    P+=sofaL();P.append((flat(cyl((0,FL,.55),(0,FL+.012,.55),1.05,70)),None,Q['wine'],'cloth','rug'));P.append((flat(cyl((0,FL+.012,.55),(0,FL+.016,.55),.93,70)),None,Q['ivory'],'cloth','rug2'));P.append((flat(cyl((0,FL+.016,.55),(0,FL+.020,.55),.80,70)),None,Q['aqua'],'cloth','rug3'))
    # window with the evening, picture, lamp
    P.append((cat(BX(-.98,-.10,.36,.41,ZB,ZB+.07),BX(-.98,-.10,1.30,1.35,ZB,ZB+.05),BX(-.98,-.93,.36,1.35,ZB,ZB+.05),BX(-.15,-.10,.36,1.35,ZB,ZB+.05),BX(-.56,-.52,.36,1.35,ZB,ZB+.04),BX(-.98,-.10,.84,.87,ZB,ZB+.04)),None,Q['cream'],'x','win'));P.append((BX(-.94,-.14,.40,1.31,ZB,ZB+.012),None,Q['jean'],'x','pane'))
    cur=[]
    for s,x0 in((1,-1.20),(1,-.10)):cur.append(grid(lambda u,v,x0=x0:(x0+u*.24,1.42-v*1.50,ZB+.08+.028*math.sin(u*22+v*1.2)),60,14))
    P.append((cat(*cur),None,Q['emer'],'cloth','cur'));P.append((cyl((-1.28,1.43,ZB+.08),(.20,1.43,ZB+.08),.016),None,Q['brass'],'gloss','rod'))
    P.append((cat(BX(.42,.98,.50,1.10,ZB,ZB+.03)),None,Q['wood'],'wood','pf'));P.append((BX(.46,.94,.54,1.06,ZB,ZB+.034),None,Q['ivory'],'x','pic'))
    lx,lz=1.30,-.98;th=np.linspace(0,2*np.pi,40,endpoint=False);P.append((cat(cyl((lx,FL,lz),(lx,.46,lz),.016),cyl((lx,FL,lz),(lx,FL+.03,lz),.13,30)),None,Q['brass'],'gloss','pole'));P.append((loft([np.stack([lx+r*np.sin(th),np.full(40,y),lz+r*np.cos(th)],1) for r,y in((.20,.38),(.12,.68))]),None,Q['moon'],'flatc','shade'))
    return P
LAMP=np.array([1.26,.50,-.80])
def lampk(X,m,r=1.9):
    d=np.sqrt(((X-LAMP)**2).sum(-1));h,w=m.shape;return np.floor(np.clip(1.25-d/r,0,1)*7+bb_(h,w)+.5)/7*m
def lit(im,X,m,amb=(.70,.64,.84),k0=1.):
    k=lampk(X,m)[...,None]*k0;return np.clip(im.astype(float)*(np.array(amb)+k*np.array([.66,.52,.18]))+k*np.array([16,8,0]),0,255).astype(np.uint8)
def bake_room(cam,w=300,h=520,aon=20):
    d=render(room(),cam,w,h,aon=aon,aol=.35,edge=.02,line=(24,10,26));im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];A=d['A'];X=d['X'];b=bb_(h,w)+.5;x,y,z=X[...,0],X[...,1],X[...,2]
    # printed paper: leaves on a diamond grid
    p=nm=='paper';c=.155;j=np.floor(y/c);u=((x/c+.5*(j%2))%1-.5)*c;v=(y/c%1-.5)*c;s=np.where(np.floor(x/c+.5*(j%2))%2>0,1,-1);a=u*.80+s*v*.60;bb=-s*u*.60+v*.80;lf=p&((a/.018)**2+(bb/.045)**2<1);im[lf]=im[lf]*np.array([.80,.80,.62]);im[lf&(np.abs(a)<.55/cam['ppm'])]*=1.18;dt=p&(np.hypot(((x/c+.5*(j%2)))%1-.0,(y/c%1))<.09);im[dt]=im[dt]*np.array([.92,.70,.62])
    f=nm=='floor';pl=np.floor(z/.14);jn=(np.abs(z/.14-np.round(z/.14))<.5/cam['ppm']/.14*1.4)|(np.abs((x+pl*.37)%.9)<.6/cam['ppm']);gr=.06*np.sin(x*20+pl*9+3*np.sin(z*60));im[f]=(im*(1+gr[...,None]+.10*(np.sin(pl*5.3))[...,None]))[f];im[f&jn]*=.62
    # evening sky
    k=nm=='pane';u=(y-.40)/.91;sk=hx('ffd890 ffb070 f58a78 c86a92 8a58a4 54489a');im[k]=sk[np.clip((u*6+(b-.5)*.9).astype(int),0,5)][k];hl=k&(u<.16+.05*np.sin(x*23)+.04*np.sin(x*51));im[hl]=(70,52,104);sn=k&(np.hypot(x+.36,(y-.62))<.085);im[sn]=(255,246,206)
    # picture: boat-less dunes
    k=nm=='pic';u=(y-.54)/.52;im[k]=hx('e8c088 d89868 b87058 8ab0b8 a8ccc8 cce4da')[np.clip(((u+.12*np.sin(x*14)*(u<.5))*6+(b-.5)*.8).astype(int),0,5)][k]
    out=lit(im,X,d['m']);sh=nm=='shade';out[sh]=np.clip(out[sh]*1.1+20,0,255);out[(nm=='pane')]=np.clip(im[nm=='pane']*.98,0,255);out[~d['m']]=(20,10,26)
    # window glow on the floor side is left out: evening
    return dict(im=out.astype(np.uint8),z=d['z'].astype(np.float32),pid=d['pid'].astype(np.int8),names=d['names'])
def sprite_(d,cam):
    X=d['X'];im=lit(d['im'],X,d['m'],(.80,.72,.86));ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=im[a:b,c:e],m=d['m'][a:b,c:e],o=(c,a),z=d['z'][a:b,c:e].astype(np.float32))
def paste(a,q,al=1.):
    x,y=q['o'];h,w=q['m'].shape;m=q['m'];a[y:y+h,x:x+w][m]=q['im'][m];return a
# children: who,skin,hair,top,trousers,bunch,tie
LK_.clear();LK_.extend([('girl',0,0,'ylw','navy',True,'coral'),('boy',1,1,'white','slate',True,''),('boy',0,2,'mint','navy',True,'')])
KSZ=(.60,.66,.53);KX=(-.24,.27,.72)
def kidP(i,q=0.,yaw=0.):
    a=math.sin(6.283*q);b=math.cos(6.283*q);s=KSZ[i];P=dict(SITC,sc=s,root=(KX[i],SY+.115*s/.6*1.0,-.62),rroot=(0,(-14,-18,-24)[i],0),knL=(76+9*a,0,0),knR=(76-9*a,0,0),neck=(-9+2*b,(-20,-24,-22)[i]+yaw,3*a),waist=(1,0,0),shL=(-26,0,-6),shR=(-26,0,6),elL=(-46,-26,0),elR=(-46,26,0));return P
def kidshot(i,cam,q=0.,w=300,h=520,lid=.05,**k):
    import cls;d=shot(child2(i,kidP(i,q,**k),lid,sm=1.),cam,w,h,i=i,f=dict(lid=lid,red=.4),aon=12,edge=.014);return d
YA=128
OF=dict(root=(-.66,-.03,.34),rroot=(0,YA,0),waist=(20,0,0),neck=(-2,10,0),hipL=(-8,0,-3),hipR=(8,0,3),knL=(12,0,0),knR=(12,0,0))
FW=rot(0,YA,0)@np.array([0,0,1.]);SD=rot(0,YA,0)@np.array([1.,0,0])
def offer(ext=1.,dy=0.,sh=0.,**k):
    """he holds the plate out; ext 0 near the chest .. 1 held out"""
    P=dict(OF);P.update(k);c=np.array([P['root'][0],.13+dy-.03,P['root'][2]])+FW*(.33+.13*ext)
    for s in(1,-1):P=reachg(P,s,c+SD*(.085+sh)*s+np.array([0,-.012,0])-FW*.05,(-30,4,-45,14),w=.0003)
    P['twL'],P['twR']=85,-85;return P,c
