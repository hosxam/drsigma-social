import os,sys
s=open('/home/claude/px/vid/rvspray/hnd.py').read().split("if __name__=='__main__':")[0].replace('/vid/rvspray/','/vid/cherrylid/');exec(s)
W3=hx('5a3a1c 7e5628 a87a40 c89c5c e0ba7c eed09a f8e4bc fff4dc ffffff');CO=hx('343a50 505a72 727e94 929eb0 b0bac8 c8d0da dce2e8 ecf0f3 f8fafb ffffff ffffff');SKN_=P_['skin'];SLV=hx('08101c 0c2834 124450 1c626c 2c8088 4a9ea2 74bab8 a0d2cc c8e6e0 e6f4f0 ffffff')
def bx(x0,x1,y0,y1,z0,z1):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(4):m=m.subdivide()
    v=m.vertices.copy();e=np.clip((y1-.09-v[:,1])/-.09,0,1);v[:,2]=(z0+z1)/2+(v[:,2]-(z0+z1)/2)*np.sqrt(np.clip(1-e*e,0.02,1));return trimesh.Trimesh(v,m.faces,process=False)
if __name__=='__main__':
    o_={}
    C1={2:(66,74,40),3:(70,78,44),4:(74,80,44),5:(78,82,44),1:(26,34,40)};S1={2:4,3:1,4:-3,5:-7,1:-30}
    o=list(spray(C1,S1,mir=-1,press=0,top=.25,LN=.95));st=bx(-.018,.018,-.75,1.45,-.10,.10);O._C['g']=[('g',o[0])];O._C['st']=[('st',st)]
    arm=lathe([(0,0),(.19,0),(.20,.1),(.21,.4),(.235,.9),(.26,1.6),(0,1.6)],36);v=arm.vertices;print('hand bounds',o[0].bounds.round(2).tolist(),'thumb',o[7].round(2).tolist())
    d=O.sprite([('g','.',GL,'skin'),('st','.',W3,'bone')],w=300,h=340,ext=3.3,cen=(.45,.25,0),yaw=38,pitch=8,aon=20,aol=.3,edge=.004);p=d['pix'](np.array([0,1.4,0]));q=d['pix'](np.array([o[0].bounds[1][0],0,0]));o_['stick']=dict(im=d['im'],m=d['m'],tip=tuple(map(float,p)),wr=tuple(map(float,q)));R=[d]
    # the hand that catches the wrist : gripped axis vertical
    C2={2:(38,44,26),3:(40,46,28),4:(42,48,28),5:(46,48,28),1:(6,22,22)};S2={2:5,3:1,4:-3,5:-8,1:-14}
    o=list(spray(C2,S2,mir=-1,press=0,top=.4,LN=2.,r=.25));J=o[7];rr=.26;fa=lathe([(0,-2.4),(.36,-2.4),(.335,-1.2),(.30,-.62),(.285,-.6),(.285,-.56)],40);cf=lathe([(.262,-.60),(.268,-.2),(.255,.5),(.24,1.05),(.262,1.08),(.262,1.12),(0,1.12)],40);O._C['g2']=[('g2',o[0])];hv=np.asarray(o[0].vertices);xs=np.linspace(1.25,3.1,24);RG=[];th=np.linspace(0,2*np.pi,40,endpoint=False)
    for i,x in enumerate(xs):q=hv[np.abs(hv[:,0]-min(x,2.9))<.06];cy,cz=(q[:,1].max()+q[:,1].min())/2,(q[:,2].max()+q[:,2].min())/2;ra=(np.ptp(q[:,1])+np.ptp(q[:,2]))/4+.07+.05*(i<2)+.012*np.sin(i*1.3+2*np.sin(th*2));RG.append(np.stack([np.full(40,x),cy+ra*np.cos(th),cz+ra*np.sin(th)],1))
    n_=40;F_=[];[F_.extend([(j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+i),(j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i)]) for j in range(23) for i in range(n_)];slv=trimesh.Trimesh(np.concatenate(RG),np.array(F_),process=False);slv.fix_normals();O._C['cs']=[('cs',slv)];O._C['sl']=[('sl',fa)];O._C['cu']=[('cu',cf)]
    for nm,L in(('catch',[('g2','.',SKN_,'skin'),('sl','.',CO,'bone'),('cu','.',GL,'skin')]),('grab',[('g2','.',SKN_,'skin'),('cs','.',CO,'bone')])):
        d=O.sprite(L,w=300,h=340,ext=3.3,cen=(.30,-.2,0),yaw=30,pitch=6,aon=20,aol=.3,edge=.004);o_[nm]=dict(im=d['im'],m=d['m'],ax=tuple(map(float,d['pix'](np.array([0,1.1,0])))),c=tuple(map(float,d['pix'](np.array([0,0,0])))));R.append(d)
    pickle.dump(o_,open(HERE+'a/hands.pkl','wb'));show(R,HERE+'ref/h.png',(40,30,60),2)
