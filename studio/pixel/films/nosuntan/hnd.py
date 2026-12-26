"""the back of his right hand, knuckles towards us"""
from pose import *
import handrig as HR_
S_=hx('4a2028 6e3438 92524e b27468 cc9484 deb0a0 ecc8b8 f6dccf fcebe2 fff6f0');RD_=hx('4a1a24 742c34 9a464a bc6660 d48878 e6a896 f2c4b4 fad8cc feebe2 fff6f0')
WH=hx('2c3a5a 42547a 5a7098 7690b4 92accc aec6de c8daec dce8f4 ecf4fa fafcff ffffff')
R_=Rv(u*.97-lat*.10,-n*.86+lat*.20+u*.22);Cn=wr+u*.24+R_[0]*.13;EX=3.0
def one(aon,**kw):
    o=shot(R_,Cn,EX,300,520,aon,sub=2,**kw);h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=np.where((o['red']+bb*.7>.62)[...,None],RD_[ix],S_[ix]);k=o['nail']>0;im[k]=np.clip(im[k]*.7+np.array([255,214,206])*.3,0,255);im[o['ne']]=im[o['ne']]*.7;im[o['e']]=(26,8,18)
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=o['m'],mcp=[tuple(map(float,o['jp'][f][0])) for f in(2,3)])
def slv(kw,c0,off,wv):
    m,r,I=build(sub=1,**kw);c=(m.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces[c<c0],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(wv*np.sin(al*17+((v-wr)@lat)*5))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3)
    IR,t,N,P=cast(q,R_,Cn,EX,300,520);M=t>=0;M&=cv2.morphologyEx(M.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))>0;A=ao(IR,t,N,P,.5,14,1);L=np.array([-.48,.60,.64]);L/=np.linalg.norm(L);v=.10+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A;bb=np.tile(B8,(66,38))[:520,:300];im=WH[np.clip(np.floor(v*11+bb*.75),0,10).astype(int)];e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0);im[e]=(14,8,24);return dict(im=im.astype(np.uint8),m=M)
K=lambda q:dict(curl={2:(8+26*q,12+30*q,6),3:(10+26*q,14+30*q,7),4:(12+26*q,16+30*q,7),5:(14+24*q,18+28*q,8),1:(4,10,10)},spr={f:SPR[f]*(1.1-.5*q) for f in SPR},op=(0,0),flex=0)
if __name__=='__main__':
    o=dict(h=[one(12,**K(q)) for q in np.linspace(0,1,5)],cuf=slv(K(0),-.36,.07,.010));pickle.dump(o,open('/home/claude/px/vid/nosuntan/a/hand.pkl','wb'),4)
    I=[]
    for q in(o['h'][0],o['h'][4]):
        i=np.full((520,300,3),(60,90,130),np.uint8);i[q['m']]=q['im'][q['m']];i[o['cuf']['m']]=o['cuf']['im'][o['cuf']['m']]
        for x,y in q['mcp']:cv2.circle(i,(int(x),int(y)),9,(255,60,60),2)
        I.append(i)
    cv2.imwrite('/home/claude/px/vid/nosuntan/t/hand.png',np.concatenate(I,1)[...,::-1]);print(o['h'][0]['mcp'])
