"""whole beating heart with the duct as a real tube: left front view and straight front view (with lungs)"""
from heartgeo import *
import pickle,cv2,organ
import importlib.util,time
t0=time.time()
c=cen_();R=nview(YAW,PIT);d=sprite(LAY,300,520,ext=520/S_,cen=c,yaw=YAW,pitch=PIT,aon=1,deform=warp);P=d['P'];pid=d['pid']
SQ=lambda x,y:((x-150)*.912+164,(y-260)*.912+230)
def at(px,ids):
    x,y=[int(round(v)) for v in px]
    for r in range(0,30):
        for a in range(max(0,y-r),y+r+1):
            for b in range(max(0,x-r),x+r+1):
                if pid[a,b] in ids:return P[a,b]
a=at(SQ(108,254),(8,10))-R[2]*.011;b=at(SQ(196,172),(11,19))-R[2]*.017
def tube(p,r,n=20):
    V=[];F=[]
    for i,q in enumerate(p):
        t=p[min(len(p)-1,i+1)]-p[max(0,i-1)];t=t/np.linalg.norm(t);u=np.cross(t,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(t,u)
        for j in range(n):an=j/n*2*np.pi;V.append(q+(u*np.cos(an)+w*np.sin(an))*r[i])
    for i in range(len(p)-1):
        for j in range(n):A,B=i*n+j,i*n+(j+1)%n;F+=[[A,A+n,B],[B,A+n,B+n]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
u=np.linspace(0,1,14)[:,None];path=a*(1-u)+b*u+R[2]*.002*np.sin(np.pi*u);DCT=hx('2c0a1e 541630 822a44 ae465a d06c70 e8968a f6bea8 fde0ce fff6ee ffffff ffffff')
organ._C['duct']=[('duct',tube(path,np.full(14,.0058)))];organ._C['ductn']=[('duct',tube(path,.0058*(1-.55*np.sin(np.pi*u[:,0]))))]
if __name__=='__main__':
    O={};n=8
    O['side']=[(lambda q:(q['im'],q['m']))(sprite(LAY+[('duct','.',DCT,'smooth')],300,520,ext=.2665,cen=(.016,.512,.02),yaw=YAW,pitch=PIT,aon=9,deform=beatwarp(i/n))) for i in range(n)];print(time.time()-t0)
    v0=(path[7]-np.array([.016,.512,.02]))@R.T*(520/.2665);O['sduct']=(v0[0]+150,260-v0[1])
    pickle.dump(O,open(D_+'a/whole.pkl','wb'));show([dict(im=O['side'][0][0],m=O['side'][0][1]),dict(im=O['side'][2][0],m=O['side'][2][1]),dict(im=O['side'][3][0],m=O['side'][3][1])],D_+'w/wh.png',k=2);print(O['sduct'],time.time()-t0)
    M_=[(lambda q:(q['im'],q['m']))(sprite(LAY+[('duct','.',DCT,'smooth')],96,130,ext=.215,cen=(.016,.510,.02),yaw=YAW+8,pitch=PIT,aon=9,deform=beatwarp(i/n))) for i in range(n)]
    v0=(path[7]-np.array([.016,.510,.02]))@nview(YAW+8,PIT).T*(130/.215);O['mini']=M_;O['mduct']=(v0[0]+48,65-v0[1]);pickle.dump(O,open(D_+'a/whole.pkl','wb'));show([dict(im=M_[0][0],m=M_[0][1])],D_+'w/mi.png',k=4)
