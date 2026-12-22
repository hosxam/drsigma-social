"""airway tree like a resin cast + inhaler + school bag"""
from rend import *
OUT='/home/claude/px/vid/pluggedpipes/a/'
PAL={0:hx('10303a 1e525c 34808a 5cb0b4 98d8d4 d4f6f0 ffffff'),1:hx('3a1230 6c2448 a03e5c cc6470 ec9890 fccabc fff0e8'),2:hx('4a1024 8a1e38 c83a4c f06c64 ffac90 ffe0c8')}
def tree():
    r=np.random.default_rng(5);S=Scene();tips=[]
    ins=lambda p:(((abs(p[0]-150)-74)/60)**2+((p[1]-212)/106)**2<1) and abs(p[0]-150)>20 and not(p[0]>150 and p[1]>235 and p[0]<185)
    def tube(a,b,ra,rb,g,bend):
        n=7;u=np.linspace(0,1,n)[:,None];C=a*(1-u)+b*u+bend*np.sin(np.pi*u);S.tube(C,np.linspace(ra,rb,n),0 if g<2 else 1 if g<6 else 2,at=g,k=12 if g<4 else 7);return C
    tr=np.array([[150,18,0],[150,60,-4],[150,110,-8],[151,158,-12.]]);C=np.stack([np.interp(np.linspace(0,1,40),np.linspace(0,1,4),tr[:,i]) for i in range(3)],1);S.tube(C,13+.9*(np.sin(np.arange(40)*1.9)>0),0,at=-1,k=24)
    def grow(p,d,L,ra,g,side):
        q=p+d*L
        if g>1 and not ins(q):
            for k in range(30):
                d2=d+r.normal(0,.7,3);d2/=np.linalg.norm(d2);q=p+d2*L*.8
                if ins(q):d=d2;break
            else:tips.append(p);return
        rb=ra*.80;tube(p,q,ra,rb,g,r.normal(0,L*.06,3))
        if g>=10 or ra<.85:tips.append(q);return
        ax=r.standard_normal(3);ax-=d*(ax@d);ax/=np.linalg.norm(ax)
        for s,an in((1,r.uniform(24,38)),(-1,r.uniform(30,48))):
            a=np.radians(an);e=d*np.cos(a)+ax*s*np.sin(a);e=e+np.array([0,.10,0])+np.array([side*.05,0,0]);e/=np.linalg.norm(e);grow(q,e,max(7,L*r.uniform(.74,.90)),rb*r.uniform(.80,.97),g+1,side)
    for sd,dy,L,rr in((-1,.80,36,10.5),(1,.62,44,9.3)):
        d=np.array([sd,dy,.0]);d/=np.linalg.norm(d);q=np.array([150.,156,-12]);e=q+d*L;tube(q,e,rr,rr*.92,0,np.zeros(3))
        for dd,l,rf in((np.array([sd*.55,-.95,.1]),30,.62),(np.array([sd*.95,.10,.4]),26,.60),(np.array([sd*.42,1.,.25]),30,.74),(np.array([sd*.75,.75,-.4]),28,.66),(np.array([sd*.9,-.5,.3]),28,.55),(np.array([sd*.95,.5,.5]),28,.6)):dd=dd/np.linalg.norm(dd);grow(e,dd,l,rr*rf,2,sd)
    q=S.cast(c=(150,260,0),aon=20,aol=22);v=light(q['N'],q['ao'],None,.45,.16,.56);g=q['A'][...,2];pid=np.where(q['part']<0,255,q['part'])
    im=color(pid,v,PAL);im[edges(q['P'],q['m'],2.2)]=(26,6,20);T=np.array(tips);print(len(T));return dict(im=im,m=q['m'],g=g.astype('f4'),tips=T)
def rbox(cx,cy,cz,sx,sy,sz,r=5,R0=np.eye(3)):
    m=trimesh.creation.icosphere(3);v=m.vertices*r+np.sign(m.vertices)*(np.array([sx,sy,sz])/2-r);return v@R0.T+np.array([cx,cy,cz]),m.faces
def props():
    P={0:hx('081a4a 0e2e7c 1a4cb4 3474e0 6ca4f4 acd0fc ecf6ff'),1:hx('2a3040 5a6478 949eb0 c8d0da f0f4f8 ffffff'),2:hx('0a1436 142a5c 224488 3a68b4'),3:hx('f0ead8 fffaf0')};o={}
    for nm,yw in(('inh',28),('inh2',90)):
        S=Scene();cyl=trimesh.creation.cylinder(13,58,sections=40);R=rot(0,90);v=cyl.vertices@R.T+np.array([150,212,0]);S.add(v,cyl.faces,np.zeros((len(v),4)),1);c2=trimesh.creation.cylinder(10,9,sections=40);v=c2.vertices@R.T+np.array([150,180,0]);S.add(v,c2.faces,np.zeros((len(v),4)),1)
        v,f=rbox(150,262,0,38,74,38,11);S.add(v,f,np.c_[v,v[:,0]*0],0);a=np.radians(14);R2=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);v,f=rbox(150,288,34,30,26,46,8,R2);S.add(v,f,np.c_[v,v[:,0]*0],0);v,f=rbox(150,294,57,23,17,6,3,R2);S.add(v,f,np.zeros((len(v),4)),2)
        q=S.cast(R=rot(yw,14 if nm=='inh' else 0),c=(150,250,10),scale=1.25,aon=20,aol=40);v=light(q['N'],q['ao'],None,.5,.18,.56);pid=np.where(q['part']<0,255,q['part']);A=q['A'];lb=(pid==0)&(np.abs(A[...,1]-262)<13)&(np.abs(A[...,0]-150)<14)&(A[...,2]>17)&(A[...,2]<20);pid[lb]=3
        im=color(pid,v,P);im[edges(q['P'],q['m'],9)]=(6,10,34);o[nm]=dict(im=im,m=q['m'])
    return o
if __name__=='__main__':
    t=tree();p=props();pickle.dump(dict(tree=t,**p),open(OUT+'props.pkl','wb'))
    L=pickle.load(open('/home/claude/px/assets/lungs.pkl','rb'));l=np.full((520,300,3),70,np.uint8);h,w=L['m'].shape;print(h,w);l[:h,:w][L['m']]=L['im'][L['m']]
    cv2.imwrite(OUT+'t.png',np.concatenate([np.where(d['m'][...,None],d['im'],70).astype(np.uint8) for d in(t,p['inh'],p['inh2'])]+[l],1)[...,::-1])
