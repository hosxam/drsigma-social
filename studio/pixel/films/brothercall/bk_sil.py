"""the far end of the line: one voice, three outlines (all clothed)"""
from bset import *
C=camera(10,5,345,(.0,.42,0));o={};N_={}
Q['hr']=hx('060405 0c0809 140e10 1d1518 281e21 35292c 453739 584848 6f5d5b 8a7674 aa9894');Q['suit']=G_['dark'];Q['shirtw']=G_['sky'];Q['hr2']=G_['dark'][:]
HP=dict(root=(0,0,0),rroot=(0,14,0),neck=(6,6,4),waist=(0,0,0),sc=1.,sx=.92,twL=0.,twR=0.,shL=(2,0,-10),elL=(-14,0,0),shR=(0,0,12),elR=(-20,0,0))
UP=hands_(HP,R=((-.140,.715,.060),(.10,.95,-.10),(.95,.0,.2)))
def ph_(P):g=hpt(P,'R');return [(mv(rbox(-.034,.034,-.075,.075,-.006,.006,.004,3),rot(-6,-80,6),g+np.array([.022,.01,.012])),None,G_['white'],'gloss','phone')]
def flowers(c):
    r=np.random.default_rng(2);st=[];fl=[];c=np.array(c)
    for i in range(16):
        a=r.uniform(0,6.28);q=c+np.array([.10*math.cos(a)*r.uniform(.2,1),.20+r.uniform(-.02,.10),.08*math.sin(a)*r.uniform(.2,1)]);st.append(cyl(c-np.array([0,.10,0]),q,.005,6))
        for j in range(6):b=j*1.047;fl.append(ball(q+[.024*math.cos(b),.024*math.sin(b),.0],(.017,.017,.012)))
        fl.append(ball(q+[0,0,.008],.014))
    w=lathe([(.012,-.13),(.030,-.06),(.055,.04),(.105,.15)],22);return [(mv(w,rot(0,0,0),c),None,G_['cream'],'cloth','wrap'),(cat(*st),None,G_['wall'],'x','stem'),(cat(*fl),None,G_['rose'],'x','flow')]
def tie(P):
    f=poser(P);y=np.linspace(.575,.20,16);w=np.interp(y,[.20,.24,.52,.555,.575],[.002,.030,.016,.013,.022]);z=np.interp(y,[.2,.3,.45,.575],[.205,.205,.185,.112]);V=[];F=[]
    for a,b,c in zip(y,w,z):V+=[(-b,a,c),(b,a,c+.0),(0,a,c+.006)]
    for i in range(15):q=3*i;F+=[[q,q+3,q+2],[q+2,q+3,q+5],[q+2,q+5,q+1],[q+1,q+5,q+4]]
    V=np.array(V,float);m=trimesh.Trimesh(f(V,'h_shirt'),np.array(F),process=False);return [(m,None,G_['crim'],'x','tie')]
def wear(P):
    c=coat(dict(P,sx=1.));v=np.asarray(c[0].vertices);return [armcut('m_slv',P,G_['dark'],'cloth',lambda c:c[:,1]>-9),(c[0],c[1],G_['dark'],'cloth','coat')]
def sil(P,extra,tr='jean',shirt='shirt',ph=True):
    d=render(man(P,shirt,tr,SKB,'hr')+(ph_(P) if ph else [])+wear(P)+extra,C,aon=AO,aol=.3,edge=.02,pls=[((1.2,1.6,-1.0),1.8,.0),((-1.2,1.2,-.9),1.6,.0)]);nm=np.array(d['names']+['']);p=nm[d['pid']];return dict(m=d['m'],v=d['v'].astype(np.float32),e=d['e'],r0=d['PL'][0].astype(np.float32),r1=d['PL'][1].astype(np.float32),nz=d['N'][...,2].astype(np.float32),name=p)
FP=hands_(UP,L=((.13,.27,.27),(-.7,.35,.5),(-.4,.0,-.9)));o['bro']=sil(FP,flowers(hpt(FP,'L')+np.array([-.01,.06,.05])))
BP_=dict(UP,shL=(10,0,-22),elL=(-60,0,0));BP_=hands_(UP,L=((.19,.02,.09),(-.6,-.7,.3),(-1,0,0)));o['boss']=sil(BP_,tie(BP_),shirt='shirtw')
SP=dict(HP,rroot=(0,0,0),neck=(10,0,0),shR=(2,0,7),elR=(-12,0,0),shL=(2,0,-7),elL=(-12,0,0),twL=75.,twR=-75.);o['still']=sil(SP,[],ph=False)
save('sil',o)
def look(s,rim,base=(9,10,20)):
    a=np.zeros((520,300,3));a[:]=(30,30,44);m=s['m'];g=np.clip(s['v'],0,1);a[m]=(np.array(base)*(.6+1.2*g[...,None]))[m];r=np.clip((s['r0']+s['r1'])*1.6,0,1)*np.clip(1.15-s['nz'],0,1);a[m]+=(r[...,None]*np.array(rim))[m];return np.clip(a,0,255).astype(np.uint8)
pic('sil',[look(o['bro'],(255,170,70)),look(o['boss'],(90,200,255)),look(o['still'],(255,60,60))],1.5)
