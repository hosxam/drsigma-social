"""tablets, half tablets, two blood tubes, the computer, the blood jar with its tap"""
from base import *
PLS=[((-1.4,1.6,2.0),2.2,.2)]
AMB=(.62,.56,.70);COL=[(.62,.56,.46)]
def crop(d,a,pad=1):
    ys,xs=np.nonzero(d['m']);y0,y1,x0,x1=max(0,ys.min()-pad),ys.max()+1+pad,max(0,xs.min()-pad),xs.max()+1+pad;return dict(im=a[y0:y1,x0:x1],m=d['m'][y0:y1,x0:x1],o=(x0,y0))
def rn(L,cam,w=300,h=520,aol=.25,edge=.03,aon=14):d=render(L,cam,w=w,h=h,aon=aon,aol=aol,edge=edge,pls=PLS);d['a']=lay(d,AMB,COL);return d
def lathe(pr,n=60,c=(0,0,0)):
    th=np.linspace(0,2*np.pi,n,endpoint=False);m=loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]);return trimesh.Trimesh(np.asarray(m.vertices)+np.array(c),m.faces,process=False)
WHT=hx('3c4a72 5a6a92 7c8cb0 9caac8 bac6dc d2dcea e4ebf4 f2f6fa fcfdff ffffff ffffff')
TAB=hx('042a3c 063e54 08586e 0c7488 14909e 28aab2 48c2c4 74d8d4 a6ebe4 d4f8f2 ffffff')
def tab(half=0,gap=0.):
    """round scored tablet; half -1/1 = one side only"""
    ri=[(.001,-.16),(.80,-.16),(.94,-.12),(1.,-.05),(1.,.05),(.94,.12),(.80,.17),(.62,.215),(.3,.235),(.001,.24)];n=160;m=lathe(ri,n)
    for _ in range(1):pass
    rr=[];ys=np.array(ri);k=np.linspace(0,len(ri)-1,70);pr=[(np.interp(q,range(len(ri)),ys[:,0]),np.interp(q,range(len(ri)),ys[:,1])) for q in k];m=lathe(pr,n);v=np.asarray(m.vertices).copy();s=(v[:,1]>.10);v[s,1]-=.075*np.clip(1-np.abs(v[s,0])/.075,0,1)
    if half:
        f=np.asarray(m.faces);c=v[f].mean(1);v[:,0]=np.where(v[:,0]*half<0,0,v[:,0]);keep=c[:,0]*half>-.012;m2=trimesh.Trimesh(v,f[keep],process=False);pts=np.array([(0,y,z*r) for r,y in pr for z in(1,)]);Z=np.array([[0,y,r] for r,y in pr]+[[0,y,-r] for r,y in pr[::-1]]);F=[[0,i,i+1] for i in range(1,len(Z)-1)];cap=trimesh.Trimesh(np.concatenate([Z,Z+[.001*half,0,0]]),F,process=False);return [(flat(trimesh.Trimesh(m2.vertices,m2.faces,process=False)) if 0 else m2,None,TAB,'gloss','tab'),(cap,None,WHT,'x','cut')]
    return [(trimesh.Trimesh(v,m.faces,process=False),None,TAB,'gloss','tab')]
def mvR(L,o,R=np.eye(3)):return [(trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(o),m.faces,process=False),a,p,s,n) for m,a,p,s,n in L]
if __name__=='__main__':
    t0=time.time();o={}
    # small tumbling tablets
    r=np.random.default_rng(6);sm=[]
    for i in range(10):
        R=rot(r.uniform(0,360),r.uniform(0,360),r.uniform(0,360)) if i>2 else rot(20+22*i,0,-15+16*i);d=rn(mvR(tab(),(0,0,0),R),camera(0,0,13,(0,0,0)),40,40);sm.append(crop(d,d['a']))
    o['small']=sm
    CT=camera(-24,38,74,(0,0,0))
    for n,L in(('whole',tab()),('hl',tab(-1)),('hr',tab(1))):d=rn(L,CT,300,300);o['tab_'+n]=dict(im=d['a'],m=d['m'])
    # tubes
    def tube(col):return [(lathe([(.21,.29),(.21,.86),(.195,.86),(.195,.29)],50),None,hx('2c3c50 465c74 688098 8ca4b8 b0c6d4 cee0e8 e4f0f4 f4fafa ffffff ffffff ffffff'),'gloss','gl'),(lathe([(.001,-1.0),(.12,-.97),(.19,-.88),(.21,-.75),(.21,.30),(.001,.30)],50),None,hx('1c0206 34040c 520812 72101a 941a22 b42a2c ce443c e06a58 f09a84 fcccbc fff0ea'),'gloss','bl'),(lathe([(.001,.80),(.235,.80),(.245,.83),(.245,1.12),(.235,1.16),(.12,1.17),(.10,1.12),(.001,1.12)],50),None,col,'gloss','cap'),(lathe([(.2110,-.52),(.2130,-.52),(.2130,.05),(.2110,.05)],50),None,K['linen'],'x','lab')]
    for n,c in(('A',K['bag']),('B',hx('1a0a34 2c1254 442078 5e3298 7a4cb6 9a6ed0 b892e4 d2b6f2 e8d8fa f8f0ff ffffff'))):d=rn(mvR(tube(c),(0,0,0),rot(0,0,0)),camera(-10,8,150,(0,.08,0)),110,400);y=pick(d,'cap') if n=='A' else None;a=d['a'].copy();
    
        # (yellow stays yellow under the cool light)
    for n,c in(('A',K['bag']),('B',hx('1a0a34 2c1254 442078 5e3298 7a4cb6 9a6ed0 b892e4 d2b6f2 e8d8fa f8f0ff ffffff'))):
        d=rn(tube(c),camera(-10,8,150,(0,.08,0)),110,400);a=d['a'].copy()
        if n=='A':y=pick(d,'cap');a[y]=np.clip(a[y]*np.array([1.12,1.06,.66]),0,255)
        o['tube'+n]=dict(im=a.astype(np.uint8),m=d['m'])
    print('tubes',time.time()-t0,flush=True)
    # computer on a desk
    L=[(BX(-3,3,-.06,0,-1.5,1.5),None,K['butter'],'wood3','desk'),(BX(-3,3,-.5,3.5,-1.55,-1.5),None,K['bottle'],'wall','wall'),
       (rbox(-.86,.86,.30,1.86,-.55,.18,.09,4),None,K['blush'],'gloss','case'),(rbox(-.70,.70,.50,1.72,.17,.215,.03,3),None,K['dark'],'x','bez'),(BX(-.64,.64,.555,1.665,.216,.222),None,K['black'],'x','scr'),(rbox(-.80,.80,.0,.30,-.5,.30,.04,3),None,K['blush'],'gloss','base'),(cat(*[BX(-.62+.09*i,-.56+.09*i,.10,.20,.30,.306) for i in range(6)]),None,K['dark'],'x','vent'),(ball((.60,.15,.30),(.035,.035,.02)),None,K['bottle'],'gloss','led')]
    ks=[]
    for j in range(4):
        for i in range(11):ks.append(rbox(-.70+.127*i,-.70+.127*i+.108,.075-.012*j,.125-.012*j,.62+.12*j,.72+.12*j,.012,2))
    L+= [(rbox(-.78,.78,.0,.085,.55,1.16,.03,3),None,K['blush'],'x','kb'),(cat(*ks),None,K['linen'],'gloss','keys')]
    cm=camera(-10,12,148,(.0,.86,0));d=rn(L,cm,aol=.4);o['pc']=dict(im=d['a'],scr=pick(d,'scr'),q=proj(cm,np.array([(-.64,1.665,.222),(.64,1.665,.222),(.64,.555,.222),(-.64,.555,.222)]))[:,:2]);print('pc',time.time()-t0,flush=True)
    # the jar stand and tap (glass drawn live)
    L=[(BX(-3,3,-.08,0,-1.6,1.6),None,K['bottle'],'x','table'),(BX(-3,3,-.5,4.6,-1.65,-1.6),None,K['rose'],'wall','wall'),(rbox(-.80,.80,0,.09,-.62,.62,.03,3),None,K['plum'],'gloss','foot'),(lathe([(.001,.09),(.70,.09),(.72,.12),(.70,.20),(.66,.24),(.001,.24)]),None,K['brass'],'gloss','ring'),(lathe([(.60,2.62),(.70,2.62),(.72,2.66),(.72,2.72),(.68,2.75),(.60,2.75)]),None,K['brass'],'gloss','rim')]
    tp=[(cat(cyl((0,.52,.60),(0,.52,1.0),.075,24),cyl((0,.52,.88),(0,.30,.98),.06,24),cyl((0,.52,.80),(0,.74,.80),.035,16),cyl((0,.52,.66),(0,.52,.71),.12,24)),None,K['brass'],'gloss','tap')]
    cm=camera(0,10,135,(.0,1.52,0));d=rn(L+tp,cm,aol=.5);wh=[]
    for a in(0,15,30,45,60,75,90):
        R=rot(0,a,0);h=mvR([(rbox(-.20,.20,.72,.78,-.035,.035,.02,3),None,K['blush'],'gloss','whl')],(0,0,.80),R);e=rn(h+tp,cm);k=pick(e,'whl');wh.append(crop(dict(m=k),e['a']))
    o['jar']=dict(im=d['a'],tap=pick(d,'tap'),wh=wh,pt=proj(cm,np.array([(-.64,2.62,0),(.64,.24,0),(0,.28,.98),(0,.0,1.0),(0,.75,.8)]))[:,:2]);save('prop',o);print(o['jar']['pt'],o['pc']['q'])
    W=np.zeros((520,300,3),np.uint8)+90
    for i,s in enumerate(sm):W[10+44*(i//6):10+44*(i//6)+s['m'].shape[0],8+48*(i%6):8+48*(i%6)+s['m'].shape[1]][s['m']]=s['im'][s['m']]
    for i,n in enumerate(('tab_whole','tab_hl')):s=o[n];W[100+190*i:100+190*i+220,:][s['m'][40:260]]=s['im'][40:260][s['m'][40:260]]
    U=np.zeros((400,230,3),np.uint8)+90;U[:,:110][o['tubeA']['m']]=o['tubeA']['im'][o['tubeA']['m']];U[:,115:225][o['tubeB']['m']]=o['tubeB']['im'][o['tubeB']['m']]
    shw('prop.png',W,U,o['pc']['im'],o['jar']['im'],k=1.5)
