"""see-through left leg of the seated boy: real bones follow the skin; plus skin versions on a cushion with ice and bandage"""
from b_glass import *
import time;T0=time.time()
HK=np.array([.1235,-.3975,-.028])       # knee centre in the atlas
def pose_leg(lldir):
    P=sitP();P['llL']=np.array(lldir,float);l=nrm(lldir);up=nrm(np.array([0,0,1.])-l*l[2]) if abs(l[2])<.95 else np.array([0,1.,0]);P['ftL']=(nrm(up*1.0-l*-.15),nrm(-l));return P
def bones(I,flex):
    """fit the atlas femur to the thigh and bend the atlas knee by the same angle"""
    HD=I['HD'];kn=HD['lowerleg01.L'];hp=HD['upperleg01.L'];an=HD['foot.L'];ul=nrm(kn-hp);ll=nrm(an-kn);b=bend(flex)
    d0=nrm(np.array([.1364,-.40,-.028])-np.array([.09,.03,-.01]));fr=nrm(np.cross(np.cross(ul,-ll+ul*1e-3),ul));side=np.cross(ul,ll)
    n1=nrm(-(ll-ul*(ll@ul))) # front of the thigh points away from the shin
    M=frame_(ul,n1)@frame_(d0,[0,0,1]).T;s=np.linalg.norm(an-kn)/.428;c=kn+ul*(-.20)-n1*.20
    return {n:((v-AXC)@M.T*s+c,f) for n,(v,f) in b.items()}
def glass(lldir,sw,R,scale,c,flexoff=-12.,w=300,h=520):
    P=pose_leg(lldir);SW[0]=sw;S,I=kid(P,parts='legs',side='L',rolled=.62,ln=1);HD=I['HD'];ul=nrm(HD['lowerleg01.L']-HD['upperleg01.L']);ll=nrm(HD['foot.L']-HD['lowerleg01.L']);fx=np.degrees(np.arccos(np.clip(ul@ll,-1,1)))+flexoff
    c=HD['lowerleg01.L']+np.array(c);setdim(w,h);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=4,aol=scale,scale=scale,sel=[9]);N=q['N'];fr_=np.clip(1-N[...,2],0,1)**1.6;sf=np.where(q['m'],sfield(q['A']),0)
    B=Scene();nm=['femur','tibia','fibula','patella','articular_cartilage_of_knee','meniscus']
    for i,(n,(v,f)) in enumerate((n,bones(I,fx)[n]) for n in nm):B.add(v*[1,-1,1],f,np.c_[v*8,np.zeros(len(v))],i)
    b=B.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=12,aol=scale*.5,scale=scale);X=b['A'][...,:3]+30;v=light(b['N'],b['ao'],.5*vn(X,1.1,3)+.35*vn(X,2.6,5),.10,.14,.56);im=np.zeros((h,w,3),np.uint8);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    for k,p in((b['part']<4,hx('2e2418 544632 7c6a4e a08e6c beae8a d6c8a6 e8dec2 f4eeda fcf8ec')),(b['part']>=4,hx('1c4a5a 34788a 64a8b4 a0d4d6 d4f0ee f8ffff'))):
        k=k&b['m'];im[k]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*.75),0,len(p)-1).astype(int)][k]
    e=edges(b['P'],b['m'],.12*scale);im[e]=(24,16,30);return dict(fr=fr_.astype(np.float16),skm=q['m'],sf=sf.astype(np.float16),bim=im,bm=b['m'],kn=np.array([w/2,h/2])-((np.array(c)-HD['lowerleg01.L'])@R.T*scale*[1,-1,1])[:2],flex=fx)
RG=rot(-74,5)
boy.F_LEG=FBODY[((tod._w('upperleg','lowerleg','foot','toe')>.5)&(UL>-1.02))[FBODY].all(1)]
if __name__=='__main__':
    a=np.radians([0,14,28,42,56,66]);DL=[(.03,-np.cos(x)+.0,.10+np.sin(x)*.95) for x in a]
    if sys.argv[1:]==['test']:
        o=[glass(DL[0],.0,RG,60,(0,-.75,-.35)),glass(DL[3],1.,RG,60,(0,-.75,-.35))];r=[]
        for g_ in o:x=np.full((520,300,3),40.);x[g_['skm']]=[30,60,100];k=(g_['sf']>.35);x[k]=[170,40,50];x[g_['bm']]=g_['bim'][g_['bm']];x+=np.nan_to_num(g_['fr'].astype(float))[...,None]*np.array([90,160,200])*g_['skm'][...,None];r.append(x.clip(0,255));print(g_['kn'],g_['flex'])
        cv2.imwrite('w/t5.png',cv2.resize(np.concatenate(r,1)[...,::-1].astype(np.uint8),None,fx=1.8,fy=1.8,interpolation=0));print(time.time()-T0)
    else:
        o=dict(swing=[glass(d,.0,RG,60,(0,-.75,-.35)) for d in DL],fill=[glass(DL[0],s,RG,60,(0,-.75,-.35)) for s in np.linspace(0,1,8)]);pickle.dump(o,open('a/glass.pkl','wb'));print('glass',time.time()-T0)
