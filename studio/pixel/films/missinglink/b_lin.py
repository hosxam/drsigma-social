"""the joint lining from inside the joint: soft folds with small vessels running over them; one of them gives way"""
from b_floor import *
def lining():
    xs=np.linspace(-7,7,380);zs=np.linspace(-15,16,760);X,Z=np.meshgrid(xs,zs,indexing='ij');Pn=lambda f,s:vn(np.stack([X*1.,Z*.8,0*X],-1)+50,f,s)
    H_=.75*np.abs(Pn(.32,3))**.7*1.2+.42*Pn(.75,5)+.12*Pn(2.0,6);H_=gf(H_,2.2);G=np.stack([X,H_,Z],-1);S=Scene();S.grid(G*[1,-1,1],np.stack([H_,X,Z,0*X],-1),1)
    hh=lambda x,z:H_[np.clip(((np.asarray(x)+7)/14*379).astype(int),0,379),np.clip(((np.asarray(z)+15)/31*759).astype(int),0,759)]
    r=np.random.default_rng(9);LK_=np.array([.2,1.6])
    def run(p,a,n,rad,mid,dep=0):
        P=[np.array(p,float)]
        for i in range(n):a+=r.normal(0,.20);P.append(P[-1]+.24*np.array([np.cos(a),np.sin(a)]))
        P=np.array(P);P=np.stack([gf(P[:,0],2.5,mode='nearest'),gf(P[:,1],2.5,mode='nearest')],1);y=gf(hh(P[:,0],P[:,1]),1.5,mode='nearest')+rad*.6;S.tube(np.stack([P[:,0],-y,P[:,1]],1),rad*np.linspace(1,.55 if dep else .85,len(P)),mid,k=12)
        if dep<2:
            for j in range(4,n-4,7 if dep==0 else 6):
                if r.random()<.85:run(P[j],a+r.choice([-1,1])*r.uniform(.6,1.2),int(n*r.uniform(.3,.55)),rad*.62,mid,dep+1)
        return P
    m=None
    # the main vessel passes straight through the leak point
    t=np.linspace(-1,1,60);C=np.stack([LK_[0]+t*7.2,LK_[1]-1.1*np.sin(t*2.2)+.3*np.sin(t*7)],1);y=gf(hh(C[:,0],C[:,1]),2.,mode='nearest')+.28;S.tube(np.stack([C[:,0],-y,C[:,1]],1),.40,2,k=18)
    for j in(6,14,23,38,47,54):run(C[j],r.choice([-1,1])*r.uniform(1.1,1.8),22,.20,2,1)
    for p,a,md in(((-6.5,-7),.35,2),((6.5,-4.5),2.9,3),((-6.5,7.5),-.25,3),((6.5,9),3.5,2),((-6,-1.8),-.6,3),((0,13),-1.3,2)):run(p,a,46,.26,md,0)
    q=S.cast(R=RF,c=(0,0,0),w=300,h=540,aon=18,aol=34,scale=SC);A=q['A'];P=q['P']/SC+60;n1=vn(P,.8,3);n2=vn(P,4.,4);n3=vn(P,11.,5);v=light(q['N'],q['ao'],.7*n2+.4*n3,.45,.18,.54)+.05*n1;pid=np.where(q['m'],q['part'],255);k=pid==1;v[k]+=.10*np.clip(A[...,0][k],-.6,.9);e=edges(q['P'],q['m'],.14*SC)&(pid>1);pid[e]=200;rg=(cv2.dilate((q['part']>1).astype(np.uint8),np.ones((3,3)))>0)&k;v[rg]*=.62
    im=color(pid,np.clip(v,0,.99),{1:hx('3a0e34 6a2250 9c3e68 c8647e e68e94 f8b8ac ffdcc8 fff2e2'),2:hx('4a0410 860e1e bc2028 e2443c f47c62 ffb898 ffe4cc'),3:hx('16123e 2c2a70 484ca0 6c78c8 9aa8e2 cad4f6'),200:hx('28061c 28061c')});y=.95+hh(np.array(LK_[0]),np.array(LK_[1]));p=pw([LK_[0],float(hh(np.array(LK_[0]),np.array(LK_[1])))+.5,LK_[1]]);return dict(im=im[20:],m=q['m'][20:],leak=p[:2])
if __name__=='__main__':
    o=lining();im=o['im'].copy();im[~o['m']]=(20,4,20);print(o['leak'],time.time()-T0);pickle.dump(o,open('a/lin.pkl','wb'));cv2.circle(im,tuple(int(x) for x in o['leak']),4,(0,255,0),1);b=pickle.load(open('a/arm.pkl','rb'));L=b['leg']['base'].copy();
    for k in('band','ice'):L[b['leg'][k]['m']]=b['leg'][k]['im'][b['leg'][k]['m']]
    cv2.imwrite('w/t10.png',cv2.resize(np.concatenate([im,np.where(b['arm']['m'][...,None],b['arm']['im'],90).astype(np.uint8),L],1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
