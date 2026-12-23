from handrig import *
from scipy.optimize import minimize
OUT='/home/claude/px/vid/secondcoffee/'
A0={2:(4,9,5),3:(5,10,6),4:(7,12,7),5:(9,13,7),1:(-4,4,8)};S0=dict(SPR)
def jj(curl,spr,op):
    o={}
    for f in range(1,6):
        G=np.eye(4);q=[]
        for j in range(1,4):
            h,t=B[f'finger{f}-{j}.L'];d=t-h;d/=np.linalg.norm(d);ax=np.cross(n,d) if f>1 else np.cross(n*.55+lat*.83,d);R=rot(ax,-np.radians(curl[f][j-1]))
            if j==1:R=rot(n,np.radians(spr[f]))@R
            if j==1 and f==1:R=rot(u,np.radians(op[0]))@rot(n,np.radians(op[1]))@R
            G=G@aff(R,h);q.append(G[:3,:3]@h+G[:3,3])
        q.append(G[:3,:3]@t+G[:3,3]);o[f]=q
    return o
MC={2:66,3:70,4:74,5:76}
def full(x):
    c={2:(MC[2],5,2),3:(MC[3],5,2),4:(MC[4],5,2),5:(MC[5],6,2),1:(x[4],x[5],x[6])};s={2:x[0],3:x[1],4:x[2],5:x[3],1:0};return c,s,(x[7],x[8])
W_={(2,3):.172,(3,4):.168,(4,5):.150}
def cost(x):
    c,s,op=full(x);o=jj(c,s,op);e=0
    for (a,b),w in W_.items():
        for j in(1,2,3):e+=(abs((o[a][j]-o[b][j])@lat)-w)**2*30+((o[a][j]-o[b][j])@np.cross(lat,o[3][3]-o[3][0]))**2*0
    # thumb tip: on the palm side of the middle finger's first bone
    d=o[3][3]-o[3][0];d/=np.linalg.norm(d);pn=np.cross(lat,d);pn*=np.sign(pn@(-u));tg=(o[3][0]*.45+o[3][2]*.55)+pn*.26+lat*.10
    e+=((o[1][3]-tg)**2).sum()*3;e+=2e-4*(max(0,-x[5])**2+max(0,-x[6])**2+max(0,x[5]-45)**2+max(0,x[6]-35)**2+max(0,abs(x[4])-35)**2)+8e-5*(x[4]**2+x[7]**2*.5+x[8]**2)+1e-5*(x[0]**2+x[1]**2+x[2]**2+x[3]**2);return e
def fit():
    r=min((minimize(cost,np.array([0,0,0,0,10,15,10,a,b],float),method='Powell',options=dict(maxiter=4000)) for a in(-50,40) for b in(-20,20)),key=lambda r:r.fun);print(r.fun,r.x.round(1));return r.x
XF=[None]
def spasm():
    if XF[0] is None:XF[0]=fit()
    return full(XF[0])
def pose(q,fing=None,flex=None):
    """q spasm 0..1 for all; fing {finger: own q}"""
    c,s,op=spasm();k={f:(fing or {}).get(f,q) for f in range(1,6)};m=lambda a,b,z:a*(1-z)+b*z
    return dict(flex=m(-10,56,q if flex is None else flex),curl={f:tuple(m(a,b,k[f]) for a,b in zip(A0[f],c[f])) for f in c},spr={f:m(S0[f],s[f],k[f]) for f in s},op=(op[0]*k[1],op[1]*k[1]))
CAM=lambda a,z=lat:Rv(u*np.cos(a)-n*np.sin(a),z)
if __name__=='__main__':
    I=[]
    for R in(CAM(.65),CAM(.65,lat*.85+n*.25),CAM(.65,lat*.8+n*.5),CAM(.5,lat*.6+n*.6-u*.2)):
        for kw in(pose(0),pose(.5),pose(1),pose(1,{2:0})):I.append(view(shot(R,wr+u*.35+n*.3,2.7,270,270,8,sub=2,**kw)))
    I=np.array(I).reshape(4,4,270,270,3);cv2.imwrite(OUT+'t/h.png',np.concatenate([np.concatenate(list(I[:,j]),1) for j in range(4)],0)[...,::-1])
