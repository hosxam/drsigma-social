"""two different women, one long camera (neck to hip); hand goes to the lump"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twoexits')
from bppl import *
import geo
CW=dict(w=300,h=960,ext=960/760.,cen=(0,.418,0),yaw=0,pitch=0)
S=lambda s:hx(s)
WHO=dict(
 a=dict(sk=S('36170e 5e3020 88492f ac6643 cc8558 e0a274 eebe94 f8d6b4 fdeace fff6e8 ffffff'),hj=S('04201c 0a342e 145048 226e62 368c7c 54a896 7cc2b0 a6d8c8 cceadf e8f7f1 ffffff'),tu=S('1c1a34 302c50 48446e 645e8c 827cab a29cc4 beb8d8 d4d0e6 e6e3f1 f4f2fa ffffff'),un=S('04141a 08262e 0e3a42 185058 246870 34808a 4a98a0 68b0b6 8ec8cc b8e0e2 e0f4f4'),w=.05,h=-.035),
 b=dict(sk=S('1a0a08 341610 50261a 6e3826 8a4c32 a46442 ba7e58 ce9a76 e0b89a f0d6c2 fbeee4'),hj=S('1e040e 38081a 560e26 761834 962642 b23c54 c85c6c da828c e8a8ae f4d0d2 fdf0f0'),tu=S('04081a 0a1430 12224a 1c3466 284882 3a609e 547cb6 789acc a2bade ccdcee f0f6fc'),un=S('14060c 260a16 3a1222 501c30 682840 803a52 985068 b06c82 c890a2 dcb6c2 f0dce2'),w=-.10,h=.055))
def warp(v,p):
    v=np.array(v,float);y=v[:,1];q=np.clip((y-.64)/.07,0,1);q=q*q*(3-2*q);v[:,0]*=1+p['w']*q;v[:,1]=np.where(y>.64,.64+(y-.64)*(1+p['h']),y);return v
def unwarp(P,p):
    P=P.copy();y=P[...,1];P[...,1]=np.where(y>.64,.64+(y-.64)/(1+p['h']),y);q=np.clip((P[...,1]-.64)/.07,0,1);q=q*q*(3-2*q);P[...,0]/=1+p['w']*q;return P
def one(who,k,aon=14,hnd=True,cam=None):
    p=WHO[who];geo.TUc=p['un'];i=min(1,int(k));q=k-i;A,B=KY[i],KY[i+1];lp=lambda a,b:tuple(np.array(a)*(1-q)+np.array(b)*q);L=[('skinf','.',p['sk'],'skin'),('hijab','.',p['hj'],'x'),(D+'tunic.glb','.',p['tu'],'skin'),(D+'trous.glb','.',p['un'],'skin')]
    def df(v,n):
        n_=str(n)
        if n_ in('VH_F_skin','hijab'):return warp(hijab(v,n),p)
        return v
    def dt(v,n=''):return drape(v,n)
    L[2]=L[2]+(dt,)
    if hnd:
        m,I=hand(*mixp(A[0],B[0],q));wr,u,dd=lp(A[1],B[1]),lp(A[2],B[2]),lp(A[3],B[3]);h_,f=place(m,I,wr,u,dd);h=write('h_'+who,h_);s,_=place(sleeve(m,I,0),I,wr,u,dd);sl=write('s_'+who,s);L+=[(h,'.',p['sk'],'skin'),(sl,'.',p['tu'],'skin')]
    d=sprite(L,deform=df,**dict(CW,aon=aon,**(cam or {})));d['names'][2:]=['tunic','trous','hand','sleeve'][:len(d['names'])-2];fix2(d,p);o=pk(d);o['P']=unwarp(o['P'],p).astype(np.float32);o['cl']=np.isin(np.array(d['names']+[''])[d['pid']],['hijab']);return o
def fix2(d,p):
    P0=d['P'];d['P']=unwarp(P0,p);fix(d)
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else 8;w=sys.argv[1];o=[]
    for i in range(n):
        o.append(one(w,2*i/(n-1),aon=6 if n<3 else 14));print(w,i,round(time.time()-t0,1),flush=True)
    dump('w_'+w+('t' if n<3 else ''),o)
