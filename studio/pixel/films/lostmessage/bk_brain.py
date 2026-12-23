import sys,time;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/lostmessage')
from bgeo import *
T0=time.time()
LMA='/home/claude/px/vid/lostmessage/a/'
sl=lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),names=d['names'],view=d['view'])
def sv(n,o):pickle.dump(o,open(LMA+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
BR=hx('24101e 48203a 70344e 98505f bc7074 d6918a e8b2a4 f4d0c0 fce6da fff6f0 ffffff');CBL=hx('1e0c1c 3e1a34 642c4a 8a4460 ac6276 c8848e dea6a8 eec6c2 f8e0da fff4ee ffffff')
STM=hx('2c1a14 543626 80583a aa7e54 cca274 e2c096 f0d8b6 f8e8d2 fef6ea ffffff ffffff');GLD=hx('4a0a24 7e1434 b42a44 da4c50 f2745e fc9c78 ffc098 ffdcbc fff0dc ffffff ffffff')
GC=np.array([.0008,.8030,.0265]);ST=np.array([.0008,.8185,.0215])
P=lambda Q:Q.reshape(-1,3)
def gland(Q):
    a=ell(Q,GC+[0,0,.0018],(.0074,.0046,.0048));b=ell(Q,GC+[0,.0003,-.0042],(.0048,.0042,.0034));return smin(a,b,.0022)+(VN(P(Q),420,4)*.00022).reshape(Q.shape[:-1])
def stalk(Q):return smin(cone(Q,ST,GC+[0,.003,-.0022],.0030,.0014),ell(Q,ST+[0,.001,0],(.0052,.0026,.0060)),.002)
reg('pg',mesh(gland,GC-.013,GC+.013,.0005));reg('ps',mesh(stalk,np.array([-.010,.800,.010]),np.array([.012,.824,.034]),.0005))
CX='gyrus|pole|cuneus|lobule|operculum|planum|cortex|insul|isthmus|piriform|region_R$|gyri|ambiens'
if __name__=='__main__':
    w=sys.argv[1]
    A=names('brain');
    ALL=[('brain','cerebellum|cerebellar_vermis',CBL,'brain'),('brain','pons|medulla|peduncle|optic_chiasm|optic_tract|olfactory_tract|olfactory_bulb',STM,'smooth'),('brain','(?i)^(?!.*(cerebell|pons|medulla|peduncle|optic_chiasm|optic_tract|olfactory_tract|olfactory_bulb|ventricle|tentor)).*$',BR,'brain'),('ps','.',STM,'smooth'),('pg','.',GLD,'lobe')]
    OTH='(?i)^(?!.*(cerebell|pons|medulla|peduncle|optic_chiasm|optic_tract|olfactory_tract|olfactory_bulb|ventricle|tentor)).*'
    HALF=lambda s:[('brain','(cerebellum|cerebellar_vermis).*_%s$'%s,CBL,'brain'),('brain','(pons|medulla|peduncle|optic_tract|olfactory_tract|olfactory_bulb).*_%s$|optic_chiasm'%s,STM,'smooth'),('brain',OTH+'_%s$'%s,BR,'brain')]
    G2=[('ps','.',STM,'smooth'),('pg','.',GLD,'lobe')]
    if w=='t':
        o=[]
        for s in 'LR':o.append(sprite(HALF(s)+G2,w=300,h=360,ext=.24,cen=(0,.845,0),yaw=90,pitch=-6,aon=8))
        o.append(sprite(HALF('R')+G2,w=300,h=360,ext=.08,cen=(0,.812,.026),yaw=90,pitch=-6,aon=8));o.append(sprite(HALF('L')+G2,w=300,h=360,ext=.08,cen=(0,.812,.026),yaw=90,pitch=-6,aon=8))
        show(o,LMA+'../w/t.png',k=1)
    else:
        c=dict(w=300,h=520,ext=.30,cen=(0,.838,.005),yaw=48,pitch=-34,aon=20);sv('br_whole',dict(b=sl(sprite(ALL,**c)),px=nview(48,-34)))
        c=dict(w=300,h=520,ext=.30,cen=(0,.838,.012),yaw=90,pitch=-6,aon=20);sv('br_med',dict(b=sl(sprite(HALF('R'),**c)),g=sl(sprite(G2,**c))))
        c=dict(w=300,h=520,ext=.112,cen=(0,.794,.030),yaw=90,pitch=-6,aon=20,aol=.02);d=sprite(HALF('R'),**c);g=sprite(G2,**c);sv('br_near',dict(b=sl(d),g=sl(g),gc=tuple(float(x) for x in g['pix'](GC)),st=tuple(float(x) for x in g['pix'](ST))))
