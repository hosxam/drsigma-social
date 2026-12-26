"""the hook: front of her in the car seat, belt slack -> tight; same view with the belt low across the hips"""
from bb import *
SITF=dict(root=(0,0,0),rroot=(0,0,0),hipL=(-84,0,-5),hipR=(-84,0,5),knL=(80,0,0),knR=(80,0,0),waist=(2,0,0),neck=(4,0,0),shL=(-14,0,-10),shR=(-14,0,10),elL=(-30,0,0),elR=(-30,0,0),twL=85.,twR=-85.)
CF=camera(0,12,430,(0,.36,.1))
PLF=[((-1.3,1.7,1.9),2.3,.30),((1.6,.4,.6),1.3,.2)]
def seat():
    s=[rbox(-.30,.30,-.30,-.10,-.35,.62,.07,4)];b=rbox(-.29,.29,-.12,.70,-.34,-.15,.07,4);h=rbox(-.15,.15,.74,.98,-.33,-.20,.05,4);bol=cat(rbox(-.36,-.25,-.10,.58,-.30,-.02,.05,4),rbox(.25,.36,-.10,.58,-.30,-.02,.05,4))
    p=cat(cyl((-.06,.68,-.26),(-.06,.78,-.26),.012),cyl((.06,.68,-.26),(.06,.78,-.26),.012))
    se=cat(*[cyl((x,-.05,-.142),(x,.62,-.142),.004,6) for x in(-.13,.13)])
    return [(cat(b,h,s[0]),None,SEAT_,'hide','seat'),(bol,None,CHAR,'hide','bol'),(p,None,STEE,'gloss','post'),(se,None,CORL,'x','seam')]
def carback():
    # window line, pillar and roof seen behind the seat
    P=[(BX(-1.4,1.4,-.7,.36,-1.3,-1.25),None,CHAR,'wall','in'),(cat(BX(-1.4,1.4,.92,1.3,-1.32,-1.2),BX(-.70,-.58,.3,1.0,-1.3,-1.2),BX(.58,.70,.3,1.0,-1.3,-1.2)),None,CHAR,'x','pil'),(rbox(-1.2,1.2,-.6,.26,-1.1,-.9,.08,4),None,SEAT_,'hide','rear')]
    return P
def her_(P,ph=None):return woman('S',P,sit=True,extra=False)[0]
def nearz(m,z=.27):
    k=np.asarray(m.vertices)[m.faces][...,2].max(1)<z;return trimesh.Trimesh(m.vertices,m.faces[k],process=False)
def belts(R,sl,low=0.,sh_=True):
    ms=[q[0] for q in R if q[4] in('top','robe','hijab','bib')];ml=ms if low==0 else [q[0] for q in R if q[4]=='top']+[nearz(q[0]) for q in R if q[4]=='robe']
    y=lp(.205,.158,low);L,C=ribbon(ml,[(-.185,y-.045),(-.10,y-.004),(0,y),(.10,y-.004),(.185,y-.045)],slack=sl*.055,nm='lap',off=.006 if low==0 else .016)
    o=list(L)
    if sh_:S,_=ribbon(ms,[(.170,.72),(.115,.575),(.02,.40),(-.09,.22),(-.185,y-.04)],slack=sl*.16,nm='sho');o+=S
    b=rbox(-.232,-.182,y-.085,y-.005,.015,.050,.010,3);o+=[(b,None,CHAR,'gloss','buck'),(rbox(-.222,-.192,y-.075,y-.055,.048,.054,.003,2),None,PC['red'],'gloss','btn')];return o,C
if __name__=='__main__':
    q='q' in sys.argv;t0=time.time();P0=SITF;o=[]
    if 'l' in sys.argv:
        R=her_(P0);sh([draw(carback()+seat()+R+belts(R,sl,1.)[0],CF,PLF,(('fskin',{}),),aon=4) for sl in(.9,0)],'low.png');sys.exit()
    if q:
        R=her_(P0);d=draw(carback()+seat()+R+belts(R,0)[0],CF,PLF,(('fskin',{}),),aon=4);print(time.time()-t0);R=her_(dict(P0,waist=(12,0,0),neck=(10,0,0)));e=draw(carback()+seat()+R+belts(R,1)[0],CF,PLF,(('fskin',dict(brow=-1)),),aon=4);f=draw(R+belts(R,0,1.)[0],CF,PLF,(('fskin',{}),),aon=4);sh([d,e,f],'b1.png')
    else:
        o=dict(f=[],low=[]);B=carback()+seat()
        def one(w,sl,kw,low=0.,belt=True):
            P=dict(P0,waist=(2+w,0,0),neck=(4+w*.5,0,0));R=her_(P);ex=[];C=None
            if belt:ex,C=belts(R,sl,low)
            d=draw(B+R+ex,CF,PLF,(('fskin',kw),),aon=9)
            _,Ch=belts(R,0,0.,False);X_=d['X'];yc=np.interp(X_[...,0],Ch[:,0],Ch[:,1]);k=np.isin(d['nm'],['top','robe']);mk=np.where(k&(np.abs(X_[...,0])<.170),np.clip(1-np.abs(X_[...,1]-yc)/.040,0,1),0);print(w,sl,low,round(time.time()-t0),flush=True)
            return dict(out=d['out'],m=d['m'],mk=mk.astype(np.float32),hole=~d['m'],belt=np.isin(d['nm'],['lap','laps','sho','shos','buck','btn']))
        o['f']=[one(*a) for a in((0,.9,{}),(5,.5,dict(mouth=.1)),(12,0.,dict(mouth=.3,brow=-.6,o=.4)),(8,0,dict(mouth=.2,brow=-.6,o=.6)),(3,0,dict(brow=-.5)),(0,0,dict(brow=-.3)))]
        o['off']=one(0,0,dict(brow=-.5),belt=False)
        o['low']=[one(0,s,dict(brow=.2),low=1.) for s in(.9,.45,0.)];o['lowl']=one(-1.5,0.,dict(brow=.2),low=1.)
        save_('hook',o);sh([o['f'][0],o['f'][2],o['off'],o['low'][0],o['low'][2]],'b1.png')
