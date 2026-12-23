from handso import *
from scipy.optimize import minimize
def jj(curl,spr,op):
    o={}
    for f in range(1,6):
        g=np.eye(4);q=[]
        for j in range(1,4):
            h,t=B[f'finger{f}-{j}.L'];d=t-h;d/=np.linalg.norm(d);ax=np.cross(n,d) if f>1 else np.cross(n*.55+lat*.83,d);R=rot(ax,-np.radians(curl[f][j-1]))
            if j==1:R=rot(n,np.radians(spr[f]))@R
            if j==1 and f==1:R=rot(u,np.radians(op[0]))@rot(n,np.radians(op[1]))@R
            g=g@aff(R,h);q.append(g[:3,:3]@h+g[:3,3])
        q.append(g[:3,:3]@t+g[:3,3]);q.append(g[:3,:3]@n);o[f]=q
    return o
reg=lambda x:2e-4*(max(0,-x[1])**2+max(0,-x[2])**2+max(0,x[1]-55)**2+max(0,x[2]-60)**2+max(0,abs(x[0])-40)**2+max(0,abs(x[3])-75)**2+max(0,abs(x[4])-45)**2)+4e-6*(x**2).sum()
def fit(cost,x0s):return min((minimize(cost,np.array(x0,float),method='Powell') for x0 in x0s),key=lambda r:r.fun)
def thumbfist():
    c={**FIST};s=SF
    def cost(x):
        o=jj({**c,1:(x[0],x[1],x[2])},s,(x[3],x[4]));tg=(o[2][1]+o[2][2])/2*.55+(o[3][1]+o[3][2])/2*.45;pn=nrm((o[2][1]+o[3][1])/2-(o[2][0]+o[3][0])/2);tg=tg+pn*.13;return ((o[1][3]-tg)**2).sum()*3+reg(x)
    return fit(cost,[(10,20,30,a,b) for a in(-50,50) for b in(-20,20)])
PB={2:(48,46,14),3:(62,58,30),4:(68,62,34),5:(70,60,32)}
def pinch():
    def cost(x):
        o=jj({**PB,2:(48+x[5],46+x[6],14),1:(x[0],x[1],x[2])},SF,(x[3],x[4]));a=o[1][3];b=o[2][3];return ((a-b)@(a-b)-.10**2)**2*60+((o[1][3]-(o[2][3]+nrm(o[2][4])*.10))**2).sum()*3+reg(x)
    return fit(cost,[(10,10,20,a,b,0,0) for a in(-50,50) for b in(-20,20)])
if __name__=='__main__':
    a=thumbfist();b=pinch();print(a.fun,a.x.round(1).tolist());print(b.fun,b.x.round(1).tolist())
    x=a.x;F1=dict(curl={**FIST,1:tuple(x[:3])},spr=SF,op=(x[3],x[4]),flex=-20);x=b.x;P1=dict(curl={**PB,2:(48+x[5],46+x[6],14),1:tuple(x[:3])},spr=SF,op=(x[3],x[4]),flex=-10);I=[]
    for kind,R,kw in(('oa',CAMA(),F1),('ra',CAMA(),F1),('oa',Rv(-u,D_+lat*.25-u*.25),F1),('ra',Rv(lat,D_+lat*.35),P1),('ra',Rv(lat+u*.5,D_*.8+lat*.6),P1),('ra',Rv(lat+u*.4,D_*.4+lat*.9),P1)):
        o=shotd(kind,R,wr+u*.5,2.35,300,360,8,**kw);q=paint(o,kind);q[~o['m']]=(60,80,96);I.append(q)
    cv2.imwrite('/home/claude/px/vid/fadedstripe/t/h2.png',np.concatenate([np.concatenate(I[:3],1),np.concatenate(I[3:],1)],0)[...,::-1])
