"""MakeHuman left hand from the back / thumb side, with the anatomical snuffbox modelled: two tendon ridges (EPL; APL+EPB) framing a hollow over the scaphoid"""
from rend import *
import handrig as HR
YV=-42.                       # view yaw that looks straight into the hollow
RV=nview(YV,0);_b0=HR.build
EPL=[(.45,-1.9),(.62,-.9),(.98,.4),(1.55,1.9),(2.35,3.3),(3.4,4.55),(4.7,5.6)]     # in view plane coords (cm) of RV, after looking
EPB=[(1.75,-1.6),(1.95,-.5),(2.12,.6),(2.50,1.8),(3.2,2.95),(4.5,4.25)]
def pol(X,Y,P):
    d=np.full(X.shape,99.)
    for (a,b),(c,e) in zip(P,P[1:]):vx,vy=c-a,e-b;q=np.clip(((X-a)*vx+(Y-b)*vy)/(vx*vx+vy*vy),0,1);d=np.minimum(d,np.hypot(X-a-vx*q,Y-b-vy*q))
    return d
SM=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
AMP=dict(h=1.,press=0.)
HC=(1.58,1.05)
HR.PC=[]
def build(**kw):
    k=kw.pop('tense',1.);pr=kw.pop('press',0.);m,r,I=_b0(**kw)
    q=tocm(r.vertices)@RV.T;x,y=q[:,0],q[:,1];n_=np.asarray(r.vertex_normals);nv=np.stack([n_@lat,n_@u,-(n_@n)],-1)@RV.T;f=SM(nv[:,2],.05,.45)
    a=pol(x,y,EPL);b=pol(x,y,EPB);fa=SM(y,-1.9,-.2)*(1-SM(y,5.,6.6));d=k*(.20*np.exp(-(a/.17)**2)*fa+.13*np.exp(-(b/.20)**2)*fa)
    w=np.exp(-((x-HC[0]-.42*(y-HC[1]))/.36)**2-((y-HC[1])/1.05)**2);d=d-(.06+.26*k)*w-pr*.40*np.exp(-((x-HC[0])**2+(y-HC[1])**2)/.38**2);d*=f
    m.vertices=np.asarray(m.vertices)+np.asarray(m.vertex_normals)*(d/KS)[:,None];return m,r,I
HR.build=build
RM=lambda yaw,pitch=0,roll=0:nview(yaw,pitch,roll)@np.stack([lat,u,-n])
def hand(yaw,c,ppm,w=300,h=520,aon=20,pitch=0,roll=0,**kw):
    o=HR.shot(RM(yaw,pitch,roll),tomh(np.array(c,float)),h/ppm/KS,w,h,aon,**kw);o['cam']=(nview(yaw,pitch,roll),np.array(c,float),ppm);return o
FIN={2:(8,18,10),3:(12,22,12),4:(16,26,14),5:(20,26,14)}
INN={**FIN,1:(-22,-10,-12)};OUTT={**FIN,1:(2,4,2)}
def tpose(k):return dict(curl={**FIN,1:tuple(a+(b-a)*k for a,b in zip(INN[1],OUTT[1]))},spr={**SPR,1:16-18*k},tense=float(SM(np.array(k),.3,1.)))
