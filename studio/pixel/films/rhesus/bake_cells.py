from r3 import *
HIS=hx('2c0208 540610 860c1a b81824 dc3230 f25c48 fc8c6c ffbc9c ffe4d2 ffffff');HER=hx('18030e 32081c 520e2a 74183a 942a4a b04660 c86c80 dc98a4 f0ccd0 ffffff')
GOLD=hx('3c1c02 6e3c04 a86808 dc9a18 fcc83c ffe686 fffadc ffffff');ENE=hx('1c0a3c 3a1a74 6230b0 8e50e0 b47cfa d4aeff f0deff ffffff');ANT=hx('062c1c 0a5230 148446 2cb85c 62e07e a6f8a8 e4ffdc ffffff')
def cellprims(s,R,badge,T=(0,0,0)):
    s.at(R,T);s.ell((0,0,0),(1,1,.40),1,0);s.ell((0,0,.56),(.64,.64,.44),1,0,.30,1);s.ell((0,0,-.56),(.64,.64,.44),1,0,.30,1)
    if badge:
        g=1
        for x,y,z,n in badge:
            n=np.array(n,float);n/=np.linalg.norm(n);c=np.array([x,y,z]);s.cone(c-n*.06,c+n*.10,.045,.045,2,g,0.)
            # disc facing n
            b=np.cross(n,[0,1,0.01]);b/=np.linalg.norm(b);u=np.cross(b,n);Q=np.stack([b,u,n],1);old=(s.R,s.T);s.T=s.R@(c+n*.13)+s.T;s.R=s.R@Q;s.ell((0,0,0),(BR,BR,BR*.42),2,g,.04);s.R,s.T=old;g+=1
BR=.19
def ringb(n,off=0.):   # badges around the rim, slightly to the front
    o=[]
    for i in range(n):a=off+i*2*math.pi/n;o.append((.90*math.cos(a),.90*math.sin(a),.20*(1 if i%2 else -1),(math.cos(a),math.sin(a),.55*(1 if i%2 else -1))))
    return o
def frontb():
    o=[]
    for i in range(7):a=.35+i*2*math.pi/7;o.append((.80*math.cos(a),.80*math.sin(a),.32,(.55*math.cos(a),.55*math.sin(a),.85)))
    return o
if __name__=='__main__':
    OUT={};n=12
    for nm,pal,bd in(('his',HIS,1),('her',HER,0),('hisp',HIS,0)):
        for r,tag in((17,'m'),(11,'s'),(26,'l')):
            L=[]
            for i in range(n):
                s=S();BR=.24 if r<20 else .20;cellprims(s,rotm(8+34*math.sin(i/n*2*math.pi),42*math.cos(i/n*2*math.pi),i*30),ringb(5 if r<20 else 6) if bd else None);z=int(2*r*1.36)|1;o=s.render(z,z,0,0,r,4,.5);im,m=shade(o,{1:(pal,.30,1.05),2:(GOLD,.4,1.25)},dz=.5,edge=.25,ol=(24,3,12) if nm!='her' else (10,2,14));L.append(rgba(im,m))
            OUT[nm+tag]=L
    # macro cells, 8 wobble frames
    for nm,pal,bd in(('hisX',HIS,1),('herX',HER,0),('hispX',HIS,0)):
        L=[];PO=[]
        for i in range(8):
            a=i/8*2*math.pi;s=S();BR=.17;R=rotm(-24+5*math.sin(a),16+6*math.cos(a),4*math.sin(a));fb=frontb();cellprims(s,R,fb if bd else None);z=201;sc=72;o=s.render(z,z,0,0,sc,4,.5)
            u=noise(z,z,5,3);im,m=shade(o,{1:(pal,.34,1.05),2:(GOLD,.4,1.2)},dz=.8,edge=.12,tint=.018*u);p=[]
            for x,y,zz,nn in fb:
                nn=np.array(nn)/np.linalg.norm(nn);q=R@(np.array([x,y,zz])+nn*.21);p.append((q[0]*sc+z/2,z/2-q[1]*sc,(R@nn)[2]))
            if bd:                    # embossed D
                for x,y,f in p:
                    x,y=int(round(x)),int(round(y))
                    for dx,dy in((-3,-4),(-3,-3),(-3,-2),(-3,-1),(-3,0),(-3,1),(-3,2),(-3,3),(-3,4),(-2,-4),(-1,-4),(0,-4),(1,-3),(2,-2),(2,-1),(2,0),(2,1),(2,2),(1,3),(0,4),(-1,4),(-2,4)):
                        for ex in(0,1):im[y+dy,x+dx+ex]=(94,44,4)
            L.append(rgba(im,m));PO.append(p)
        OUT[nm]=L;OUT[nm+'_p']=PO
    s=S();BR=.25;cellprims(s,rotm(-14,10,0),frontb(),);o=s.render(59,59,0,0,19.5,4,.5);OUT['hisf']=rgba(*shade(o,{1:(HIS,.30,1.08),2:(GOLD,.4,1.25)},dz=.5,edge=.2,ol=(24,3,12)))
    # antibodies: 2 Fab arms (two lobes each strand) + Fc
    def Y(sc,z,pal,ang,fat=1.):
        s=S();s.at(rotm(12,-14,ang));
        for sg in(-1,1):
            s.chain([(sg*.10,.02,0),(sg*.34,.36,.04),(sg*.62,.80,.06)],[.13*fat,.18*fat,.20*fat],1,0,.10);s.ell((sg*.30,.52,.06),(.15*fat,.24*fat,.15*fat),1,0,.06,rot=(0,0,-sg*38));s.ell((sg*.66,.86,.05),(.17*fat,.17*fat,.17*fat),2,0,.05)
            s.chain([(sg*.09,-.06,0),(sg*.11,-.45,0),(sg*.10,-.88,0)],[.12*fat,.17*fat,.18*fat],1,0,.10)
        o=s.render(z,z,0,0,sc,4,.4);p2=pal[1:];return rgba(*shade(o,{1:(pal,.4,1.1),2:(p2,.4,1.35)},dz=.55,edge=.2,ol=tuple(int(c*.45) for c in pal[0])))
    for nm,pal in(('ene',ENE),('ant',ANT)):
        for tag,sc,z,f in(('s',7.5,21,1.15),('m',12,33,1.05),('l',22,59,1.),('x',46,121,1.)):OUT[nm+tag]=[Y(sc,z,pal,i*22.5,f) for i in range(16)]
    pickle.dump(OUT,open(AD+'cells.pkl','wb'))
    show([OUT['hisX'][0],OUT['herX'][2],OUT['enex'][0],OUT['antx'][3]]+[OUT[k][i] for k in('hisl','herl','hism','herm','hiss','enel','enem','enes','antm','ants') for i in(0,4)],cols=8,k=2)
