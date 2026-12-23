from pers import *
import time
T0=time.time()
def torso():
    P=dict(ST,neck=(6,0,0));kw=dict(w=300,h=520,ext=.72,cen=(-.034,.105,0),yaw=18,pitch=4,aon=9);o={}
    for who in 'AB':
        o[who]=[];
        for A in(np.linspace(0,1.15,9) if who=='A' else np.linspace(0,.8,7)):
            d=fig(P,A,noarm='R',**kw);im=paint(d,who);o[who].append(im)
        o['m'+who]=d['m'];o['pix']=[float(z) for z in d['pix']((LUMP[0],LUMP[1],.155))];print(who,time.time()-T0,flush=True)
    return o
SK1=dict(ST,waist=(6,0,0),neck=(10,0,0),shR=(-14,0,10),shL=(-24,0,-10),elL=(-40,0,0),elR=(-34,0,0))        # at the sink
SK2=dict(SK1,waist=(14,0,3),neck=(26,0,4),shR=(-20,0,8),elR=(-52,0,0))
VO1=dict(SK1,waist=(38,0,4),neck=(26,0,0),shL=(-52,0,-12),elL=(-18,0,0),shR=(-34,20,6),elR=(-86,0,0))
VO2=dict(VO1,waist=(50,0,4),neck=(34,0,0),shL=(-64,0,-12),elL=(-14,0,0))
def sink():
    kw=dict(w=360,h=400,ext=1.12,cen=(0,.40,.12),yaw=52,pitch=5,aon=9);o={}
    def s(P):d=fig(P,0,**kw);return keep(d,small(d,paint(d),P))
    o['press']=[s(LL(SK1,SK2,k)) for k in(0,.35,.7,1.)];o['vom']=[s(LL(SK2,VO1,k)) for k in(.4,.8)]+[s(LL(VO1,VO2,k)) for k in(0,.33,.66,1.)];return o
def sinkb():
    P=dict(SK1,waist=(0,0,0),neck=(2,0,0),shR=(-4,0,12));d=fig(P,0,w=360,h=400,ext=1.12,cen=(0,.40,.12),yaw=42,pitch=5,aon=10);return keep(d,small(d,paint(d,'B'),P))
def box(a,b,r=0):
    m=trimesh.creation.box(extents=np.array(b)-np.array(a));m=trimesh.Trimesh(m.vertices+(np.array(a)+b)/2,m.faces,process=False)
    for _ in range(3):m=m.subdivide()
    return m
FR=hx('1c2626 324242 4c6260 6a847e 8aa69c a8c2b4 c4d8c8 dae8da ecf4ea f8fcf6 ffffff');CH=hx('16181e 2a2e38 444a58 626a7c 848ea2 a6b0c2 c6cede e0e6ee f2f6fa ffffff ffffff')
def fridge():
    lowp=dict(waist=(34,0,0),neck=(-14,0,0),hipL=(-74,0,-12),hipR=(-74,0,12),knL=(92,0,0),knR=(92,0,0),anL=(-18,0,0),anR=(-18,0,0),shL=(-66,0,8),shR=(-66,0,-8),elL=(-16,0,0),elR=(-16,0,0))
    up=dict(waist=(8,0,0),neck=(-6,0,0),hipL=(-22,0,-8),hipR=(-22,0,8),knL=(30,0,0),knR=(30,0,0),anL=(-8,0,0),anR=(-8,0,0),shL=(-44,0,8),shR=(-44,0,-8),elL=(-22,0,0),elR=(-22,0,0));o=[]
    for k in np.linspace(0,1,8):
        P=ground(LL(lowp,up,k));y=.20*k-.915;z0=.30;f=poser(P)
        ex=[('body',box((-.27,y,z0),(.27,y+1.18,z0+.50)),'smooth'),('door1',box((-.262,y+.02,z0+.50),(.262,y+.74,z0+.535)),'smooth'),('door2',box((-.262,y+.76,z0+.50),(.262,y+1.165,z0+.535)),'smooth'),('h1',box((-.235,y+.42,z0+.535),(-.20,y+.70,z0+.565)),'wet'),('h2',box((-.235,y+.80,z0+.535),(-.20,y+1.0,z0+.565)),'wet')]
        d=fig(P,0,extra=ex,w=300,h=400,ext=1.95,cen=(0,-.02,.24),yaw=58,pitch=6,aon=9);im=small(d,paint(d,'A',extra=[(n,FR) for n in('body','door1','door2')]+[('h1',CH),('h2',CH)]),P);o.append(keep(d,im));print('fr',time.time()-T0,flush=True)
    return o
CO1=dict(ST,waist=(12,0,2),neck=(10,0,0),shR=(-56,42,6),elR=(-122,0,0),shL=(-8,0,-10),elL=(-22,0,0));CO2=dict(CO1,waist=(30,0,3),neck=(24,0,2),hipL=(-14,0,0),hipR=(-8,0,0),knL=(16,0,0),knR=(16,0,0))
def pip():
    kw=dict(w=110,h=110,ext=1.25,cen=(0,.32,.08),yaw=50,pitch=4,aon=10);o={}
    o['cough']=[(lambda P:(lambda d:keep(d,small(d,paint(d),P)))(fig(P,0,**kw)))(LL(CO1,CO2,k)) for k in(0,.5,1.)]
    P=dict(rroot=(-90,0,0),shL=(0,0,-4),shR=(0,0,4),elL=(-10,0,0),elR=(-10,0,0),neck=(6,0,0));d=fig(P,0,w=110,h=110,ext=2.0,cen=(0,0,0),yaw=-78,pitch=10,aon=10);o['lie']=keep(d,small(d,paint(d),P));return o
def bust():
    w,h,s=300,520,1050;d=fig({},0,w=w,h=h,ext=h/s,cen=(0,.665,0.),yaw=0,pitch=0,aon=16,aol=.03,drop=('h_brow',));im=paint(d);X=d['X0'];pid=np.array(d['names']+[''])[d['pid']];x,y,z=X[...,0],X[...,1],X[...,2];sk=pid=='h_skinc';r=np.random.default_rng(4);im0=col(d,[SK,GREY,BRN,BLK,RUST]);im[sk]=im0[sk]
    hr=pid=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.6,.55));n/=n.std();q=hr&(n>.6);im[q]=np.clip(im[q]*1.22+10,0,255).astype(np.uint8);q=hr&(n<-.7);im[q]=(im[q]*.62).astype(np.uint8);ax=np.abs(x)
    b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.788,.814])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0125)**2)<1;b=np.where(lip,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b)
    hn=gaussian_filter(r.standard_normal(hr.shape),(1.5,.5));hn/=hn.std();q=sk&(z>.012)&(ax<.0655)&(b>.06)&((hn*.24+.42)<b*.95);v=.30+.13*hn+.50*(im.mean(-1)/255);B_=bb(h,w);im[q]=GREY[np.clip((v*10+B_*.8).astype(int),1,9)][q]
    for yy,a in((.846,.9),(.858,1.)):q=sk&(np.abs(y-yy-.004*np.cos(x*42))<.0007)&(ax<.036*a);im[q]=(im[q]*.72).astype(np.uint8)
    for j in(-1,0,1):q=sk&(ax>.056)&(ax<.066)&(np.abs(y-.808-(ax-.056)*j*.55)<.0006);im[q]=(im[q]*.74).astype(np.uint8)
    return keep(d,im)
if __name__=='__main__':
    for n in sys.argv[1:]:
        o=globals()[n]();dump(n,o);t=time.time()-T0;print(n,t,flush=True)
        if n=='torso':see([(o['A'][i],o['mA']) for i in(0,4,8)]+[(o['B'][6],o['mB'])],n+'.png')
        elif n=='sink':see([(x['im'],x['m']) for x in(o['press'][0],o['press'][3],o['vom'][1],o['vom'][2],o['vom'][5])],n+'.png')
        elif n=='fridge':see([(o[i]['im'],o[i]['m']) for i in(0,3,7)],n+'.png')
        elif n=='pip':see([(x['im'],x['m']) for x in(*o['cough'],o['lie'])],n+'.png')
        else:see([(o['im'],o['m'])],n+'.png')
