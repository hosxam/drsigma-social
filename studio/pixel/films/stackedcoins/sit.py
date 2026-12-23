from jump import *
import legs
from legs import splinted
def sit(smile=0.,lid=0.,scale=22,hd=(-4,2,0),spl=True,l=1.):
    P=mk(A((.12,-.12,1),(.05,-.98,.20),(.06,-.05,1),(0,1,.05)),A((.12,-.12,1),(.05,-1,.06),(.12,-.25,.95),(0,.95,.25)),(.42,-.9,.05),(.10,-.85,.5),8,hd,curl=16);P['haL']=((.05,-.75,.65),(.3,.6,.7));P['haR']=((-.05,-.75,.65),(-.3,.6,.7))
    S,I=kid(P,lid=lid,smile=smile)
    if spl:
        F=F_LEG[V0[F_LEG].mean(1)[:,0]>0];m,a=splinted(I['V'],F);S.add(np.asarray(m.vertices)*[1,-1,1],m.faces,a,12)
    R=rot(-58,6);c=np.array([0,1.2,1.4]);setdim(300,340);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=300,h=340,aon=12,aol=scale,scale=scale);d=shadeB(q,scale,lid=lid,smile=smile);k=q['part']==12;AA=q['A'];w=(AA[...,1]*3.1+.55*AA[...,2])%1;b=light(q['N'],q['ao'],None,.02,.22,.52)-.12*(w<.18);v=d['v'].astype(float)/255;pid=d['pid'];pid[k]=legs.SPL;v[k]=np.clip(b,0,.99)[k];e=edges(q['P'],q['m'],.12*scale)&k;pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);a=rgb(d);h=(I['HD']['root']-c)@R.T*scale;a['seat']=(150+h[0],170-h[1]);return a
def front(sm,l=0.,scale=30):
    S,I=kid(STAND,smile=sm,lid=l);d,q=shotB(S,scale,(0,.35,0),w=220,h=480,R=rot(-14,3),smile=sm,lid=l);return rgb(d)
if __name__=='__main__':
    o=dict(sit=[sit(),sit(lid=1),sit(smile=.8)],front=[front(.6),front(.6,1),front(0),front(0,1)]);pickle.dump(o,open('a/sit.pkl','wb'))
    r=[np.where(a['m'][...,None],a['im'],90) for a in(o['sit'][0],o['sit'][2])]+[np.where(a['m'][...,None],a['im'],90)[70:410] for a in o['front'][:3:2]];cv2.imwrite('p2.png',np.concatenate(r,1)[...,::-1].astype(np.uint8))
