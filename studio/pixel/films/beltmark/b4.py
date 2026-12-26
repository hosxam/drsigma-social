"""x-ray front view of the seated woman (clothed): belt slides from the hip bones up on to the soft part; and the side view in the car"""
from b1 import *
import organ
XF=camera(0,10,860,(0,.165,.1));CS=camera(-74,8,372,(0,.42,.13))
OG=lambda v:np.asarray(v,float)*np.array([.76,.95,.95])
BONP=hx('1e1c24 3a3640 5a545a 7c7472 9c9288 b8ae9e d0c8b4 e4decc f2eee0 fbf9f0 ffffff')
GUTP=hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade ffffff')
def org():
    def g(f,rx,skip='$^'):return cat(*[trimesh.Trimesh(OG(m.vertices),m.faces,process=False) for n,m in organ._load(f) if re.search(rx,n) and not re.search(skip,n)])
    import re,bo
    vs=[(n,m) for n,m in organ._C['spine']];cc=cat(*[trimesh.Trimesh(OG(m.vertices),m.faces,process=False) for n,m in vs if 'disc' not in n]);dd=cat(*[trimesh.Trimesh(OG(m.vertices),m.faces,process=False) for n,m in vs if 'disc' in n])
    b=[(cat(cc,g('pelvis','(?i)compact|sacrum|coccyx')),None,BONP,'x','bone'),(dd,None,PC['blue'],'x','disc')];u=[(g('sbowel','jejunum|ileum'),None,GUTP,'gloss','gut')];return b,u
def side(q=False):
    dash=[(rbox(-.7,.7,.02,.40,.86,1.3,.09,4),None,CHAR,'hide','dash'),(rbox(-.7,.7,-.9,.1,1.0,1.3,.05,3),None,CHAR,'hide','dash2'),(rbox(-.6,.6,-.56,-.50,-.5,1.3,.02,2),None,SLAT,'hide','flo'),(rbox(.27,.42,-.16,.135,-.34,.74,.05,4),None,CHAR,'hide','cons'),(rbox(.262,.43,.10,.150,-.30,.40,.022,3),None,SEAT_,'hide','arm')]
    o=[]
    for w,z,sl,kw in ((0,0,.8,{}),(4,.03,.6,dict(mouth=.1)),(9,.07,.3,dict(mouth=.3,brow=-.6)),(15,.11,0,dict(mouth=.4,brow=-.8,o=.5)),(12,.10,0,dict(mouth=.4,brow=-.8,o=.5))):
        P=dict(SITF,root=(0,0,z),waist=(2+w,0,0),neck=(4+w*1.1,0,0),shL=(-14-w*.9,0,-10),shR=(-14-w*.9,0,10),elL=(-30-w*.6,0,0),elR=(-30-w*.6,0,0));R=her_(P);ms=[r[0] for r in R if r[4] in('top','robe','bib')];ex=ribbon(ms,[(-.185,.16),(-.10,.201),(0,.205),(.10,.201),(.185,.16)],slack=sl*.05,nm='lap')[0]+ribbon(ms,[(.150,.612),(.105,.50),(.02,.37),(-.09,.22),(-.185,.165)],slack=sl*.10,nm='sho')[0]
        v=np.asarray(ex[2][0].vertices) if len(ex)>3 else None
        sho=[e for e in ex if e[4]=='sho'][0][0];t=np.asarray(sho.vertices)[:4].mean(0);a,b=t,np.array([.30,.74,-.36]);n=np.array([.0,.45,.9]);h=np.array([0,.020,.016]);st=trimesh.Trimesh(np.array([a-h,a+h,b+h,b-h]),[[0,1,2],[0,2,3],[2,1,0],[3,2,0]],process=False)
        d=draw(dash+seat()+R+ex+[(flat(st),None,WEB,'x','str')],CS,[((1.6,1.5,1.4),2.0,.3),((-1.3,1.2,1.2),1.6,.2)],(('fskin',kw),),aon=4 if q else 9);o.append(pk_(d));print('side',w,round(time.time()-t0),flush=True)
        if q and len(o)==1:continue
    return o
pk_=lambda d:dict(out=d['out'],m=d['m'],belt=np.isin(d['nm'],['lap','laps','sho','shos','str']))
if __name__=='__main__':
    q='q' in sys.argv;a_=4 if q else 10
    if 'x' in sys.argv:
        PX=[((-1.0,1.4,1.7),2.0,.35),((1.2,.5,.9),1.2,.2)];b,u=org();R=her_(SITF);o={};o['her']=pk_(draw(R,XF,PX,(),aon=a_));print(time.time()-t0,flush=True);o['bone']=pk_(draw(b,XF,PX,(),aon=a_));o['gut']=pk_(draw(u,XF,PX,(),aon=a_));print(time.time()-t0,flush=True);o['belt']=[]
        for i in range(2 if q else 9):
            l=1-(i if q else i/8);bl=[e for e in belts(R,0.,l,False)[0] if e[4] in('lap','laps')];d=draw(bl,XF,PX,(),aon=2 if q else 5);k=np.isin(d['nm'],['lap','laps']);o['belt'].append(dict(out=d['out'],m=k))
        print(time.time()-t0,flush=True)
        if not q:save_('xr',o)
        c=o['her']['out']//2
        for z in('bone','gut'):c=np.where(o[z]['m'][...,None],o[z]['out'],c)
        e=[]
        for z in(0,-1):e.append(np.where(o['belt'][z]['m'][...,None],o['belt'][z]['out'],c))
        sh([o['her'],np.uint8(c)]+[np.uint8(a) for a in e],'b4x.png')
    if 'side' in sys.argv:
        o=side(q)
        if not q:save_('side',o)
        sh(o,'b4s.png')
