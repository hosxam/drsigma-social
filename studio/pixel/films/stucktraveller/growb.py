from pr3 import *
from cutw import UT
D_=AD;o=pickle.load(open(D_+'grow.pkl','rb'));G=[]
for k in np.linspace(0,1,10):
    s=S();e=lambda a,b:a+(b-a)*k**.85
    rx,ry,cy=e(2.25,10.2),e(1.9,12.6),e(8.7,18.6);s.ell((.5,cy,0),(rx,ry,e(1.6,7.5)),1,0);s.cone((.5,cy-ry*.45,0),(.45,5.2,0),e(1.45,6.6),e(1.0,1.8),1,0,e(.6,3.2));s.ell((.45,4.5,0),(1.45,1.0,1.3),1,0,.4)
    for g in(-1,1):s.chain([(.5+g*rx*.80,cy+ry*.42,0),(.5+g*(rx*1.02+.5),cy+ry*.46,0),(.5+g*(rx*1.02+1.8),cy+ry*.46-.2,-.3),(.5+g*(rx*1.02+2.7),cy+ry*.36-1.1,-.4)],[e(.55,.9),.36,.32,.40],1,0,e(.3,.9))
    r=s.render(300,520,.5,15.,7.5,40,2.);P=r['P'];n1=noise(520,300,1.3,3,3.);n2=noise(520,300,9,5);th=P[...,0]/(1+.03*P[...,1]);t=.02*n1+.035*np.sin(th*7*(1-.6*k)+n2*1.4)
    im,m=shade(r,{1:(UT,.30,1.0)},dz=.8,edge=.8,tint=t);G.append(dict(im=im,m=m))
o['g']=G;pickle.dump(o,open(D_+'grow.pkl','wb'))
q=[]
for i in(0,3,6,9):
    im=np.zeros((520,300,3),np.uint8);im[:]=(8,20,34);b=o['b'];im[b['m']]=b['im'][b['m']];im[G[i]['m']]=G[i]['im'][G[i]['m']];q.append(im)
show(q,'/tmp/st/grow.png',k=1.2)
