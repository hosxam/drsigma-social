"""the neck without skin, thyroid gone: real larynx and windpipe, vessels; the clot fills the empty bed step by step, the windpipe narrows, the veins pinch"""
from ngeo import *
T_='test' in sys.argv;SC=3300.
CLOT=hx('12030a 240610 3a0a16 54101c 701824 8c222c a83638 c45850 de8878 f4c0b0 fff0ea')
bed=lambda s,x,y,z:np.array((TX+s*x,Y0+y,z))
def build():
    thyroid();a=bed(1,.0335,.024,Z1-.022);tip=bed(1,.0165,.001,Z1-.0055)
    reg('sup',tube(spl([a,bed(1,.030,.029,Z1-.012),bed(1,.0245,.022,Z1-.006),bed(1,.0200,.010,Z1-.0052),tip],40),np.linspace(.0019,.0014,40),12))
    a2=bed(-1,.0335,.024,Z1-.022);reg('sup2',tube(spl([a2,bed(-1,.030,.029,Z1-.012),bed(-1,.0245,.022,Z1-.006),bed(-1,.0205,.013,Z1-.0052)],40),np.linspace(.0019,.0013,40),12))
    reg('cap',ball(bed(-1,.0205,.0125,Z1-.0050),(.0022,.0018,.0020)))      # the tied-off one on the other side
    return tip
def clot(q,tip):
    if q<=0:return None
    r=.004+.062*q
    def f(Q):
        P=Q.reshape(-1,3);n=(VN(P,150,4)*.0011+VN(P,330,9)*.0006+VN(P,700,2)*.00025).reshape(Q.shape[:-1])
        g=gland(Q)-(-.0015+.0075*q);s=np.linalg.norm((Q-tip)*np.array([1,.9,.8]),axis=-1)-r
        return np.maximum(g,s)+n
    return mesh(f,(TX-.046,Y0-.055,-.005),(TX+.046,Y0+.052,.085),.0011)
def squash(q):
    def f(v,n):
        v=np.array(v,float);y=v[:,1]-Y0
        if ('trach' in n.lower() or 'cart' in n.lower()) and n not in('thy',) and v.shape[0]:
            g=np.exp(-((y+.030)/.024)**4)*(y<-.002);v[:,0]=TX+(v[:,0]-TX)*(1-.34*q*g)-.0022*q*g;v[:,2]-=.002*q*g
        if n=='jug':
            for s in(1,-1):
                k=(v[:,0]-TX)*s>0;cx=np.interp(y,[-.095,-.03,.02,.10],[.040,.0445,.0465,.048]);g=np.exp(-((y+.004)/.026)**2);up=np.clip((y-.028)/.03,0,1);sc=(1-.62*q*g)*(1+.28*q*up);v[k,0]=(TX+s*(cx+.0030*q*g)+(v[:,0]-TX-s*cx)*sc)[k];zc=Z1-.024;v[k,2]=(zc+(v[:,2]-zc)*(1+.28*q*up))[k]
        return v
    return f
if __name__=='__main__':
    print([n for n,_ in O._load('trachea')][:6],[n for n,_ in O._load('larynx')][:12]);tip=build();o=dict(st=[],yw=[]);a=5 if T_ else 15
    cam=lambda y:dict(ext=520/SC,cen=(TX,Y0-.004,Z1-.012),w=300,h=520,yaw=y,pitch=0,aol=.02,aon=a,edge=.004)
    base=[('jug','.','vein','smooth'),('car','.','artery','smooth'),('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage'),('sup2','.','artery','x'),('sup','.','artery','x'),('cap','.',P_['nerve'],'x')]
    qs=[0,.45,1.] if T_ else [0,.06,.14,.24,.36,.50,.64,.78,.9,1.]
    for q in qs:
        m=clot(q,tip);L=list(base)
        if m is not None:reg('clot',m);L.append(('clot','.',CLOT,'wet'))
        d=sprite(L,**cam(0),deform=squash(max(0,(q-.2)/.8)));o['st'].append(dict(im=d['im'],m=d['m'],cl=d['pid']==(len(d['names'])-1) if m is not None else d['m']&False));print(q,round(time.time()-t0,1),flush=True)
    o['q']=qs;o['tip']=tuple(map(float,d['pix'](tip)))
    t=sprite([('thy','.',THY,'lobe'),('tve','.','vein','x'),('tar','.','artery','x')],**cam(0));o['thy']=(t['im'],t['m'])
    px=lambda *p:tuple(map(float,d['pix'](bed(*p))));o['pt']=dict(jugR=px(1,.0465,-.002,Z1),jugL=px(-1,.0465,-.002,Z1),tr=px(1,0,-.030,Z1),jugT=px(1,.047,.05,Z1))
    dump('neck'+('_t' if T_ else ''),o);print(o['tip'],o['pt']);I=[]
    for s in o['st'][::1 if T_ else 3]:i=np.full((520,300,3),(24,20,44),np.uint8);i[s['m']]=s['im'][s['m']];I.append(i)
    i=I[0].copy();i[t['m']]=t['im'][t['m']];I.append(i);cv2.imwrite('/home/claude/px/vid/tightcollar/t/neck.png',np.concatenate(I,1)[...,::-1])
