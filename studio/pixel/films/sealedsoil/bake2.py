from bake import *
IDX=({2:(12,16,8),3:(52,62,34),4:(62,68,38),5:(66,70,38),1:(30,30,16)},{2:0,3:0,4:-2,5:-5,1:-6})
def tool(kind,yaw,roll,ext=4.6,w=300,h=520,pitch=0,A=(.14,.30,.26),B=(-.40,1.55,.42),tipd=1.05,aon=12,cen=None,needle=True,tw=0,th=None):
    I=(dict(IDX[0]),dict(IDX[1]))
    if th:I[0][1],I[1][1]=th
    m,J=norm(*hand(*I));A,B=np.array(A),np.array(B);u=(B-A)/np.linalg.norm(B-A);z=np.array([0,0,1.])-u*u[2];z/=np.linalg.norm(z);x=np.cross(u,z);R=np.stack([x,u,z],1)@rot('y',tw);tip=B+u*tipd
    L=[('h',m,GLV,'skin')]
    if kind=='hold':
        a,n=holder(2.5,needle);L.append(('t',mv(a,R,tip),STL,'cartilage'));
        if needle:L.append(('n',mv(n,R,tip),STL,'cartilage'))
    elif kind=='scal':
        a,b=scal();L+=[('t',mv(a,R,tip),STL,'cartilage'),('n',mv(b,R,tip),STL,'cartilage')]
    for n,q,_,_ in L:reg('z'+n,q)
    c=tip if cen is None else cen;d=sprite([('z'+n,'.',p,s) for n,q,p,s in L],w=w,h=h,ext=ext,cen=tuple(c),yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004);px=lambda q:tuple(float(a) for a in d['pix'](q));d['tip']=px(tip);d['nt']=px(R@np.array([-.28,.30,.02])+tip);d['nh']=px(R@np.array([.28,.10,.02])+tip);return d
def t3():
    c=(-.2,.9,.3);o=[tool('hold',180,155,cen=c,ext=4.2,th=t,tw=w) for t,w in((((30,30,16),-6),0),(((40,40,30),20),30),(((60,40,30),20),0),(((20,50,40),35),0),(((-10,40,40),-35),0),(((30,60,50),5),0))];show(o,ME+'t.png',k=1)
def t2():
    o=[tool('hold',y,r) for y,r in((180,150),(150,150),(120,150),(150,200),(0,210),(-40,210))];show(o,ME+'t.png',k=1)
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
