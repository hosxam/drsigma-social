import pickle
"""his open right palm (green sleeve) seen from above; his hand turning a box"""
from hcup import *
import hcup as HC,time
t0=time.time()
HC.SLV=hx('04140e 08261a 0e3c28 165438 226e4a 34885c 509f74 78b892 a8d2b4 d8ecda')
w,h=330,440;ext=440/126.
FLAT=dict(curl={2:(16,20,14),3:(14,20,14),4:(16,22,14),5:(20,24,16),1:(6,10,10)},spr={2:6,3:1,4:-4,5:-11,1:2},op=(20,0),flex=-6)
TURN=dict(curl={2:(30,34,20),3:(34,36,22),4:(38,38,22),5:(42,40,22),1:(10,16,16)},spr={2:4,3:0,4:-3,5:-7,1:0},op=(38,-6),flex=0)
def show_(L,f):
    I=[]
    for d in L:a=d['im'].copy();a[~d['m']]=(240,170,190);I.append(a)
    cv2.imwrite(OUT+'t/'+f,np.concatenate(I,1)[...,::-1])
if __name__=='__main__':
    q='test' in sys.argv;L=[]
    if q:
        for up,z in((U_,NN),(U_,NN*.9-U_*.35),(U_,NN*.8+LAT*.35),(U_,-NN)):
            R=Rv(up,z);L.append(scene(R,wr+U_*.35,ext,w,h,FLAT,cup=False,lx=-1,aon=5))
        for z in(NN*.5+LAT*.5+U_*.4,D_*.5+LAT*.6,LAT):
            R=Rv(U_,z);L.append(scene(R,wr+U_*.35,ext,w,h,TURN,cup=False,lx=-1,aon=5))
        show_(L,'h.png')
    else:
        os.chdir('/home/claude/px');import art;os.chdir('/home/claude/px/mesh')
        z=NN*.95-U_*.25;w,h,ppm=330,600,212.;d=scene(Rv(U_,z),wr+U_*.62+LAT*.03,h/ppm,w,h,FLAT,cup=False,lx=-1,aon=16);a=d['im'];j=d['jp'];P=lambda f,k:np.array(j[f][k]);W_=np.array(d['wr']) if 'wr' in d else None
        k2,k3,k4,k5,t0_,t1_=P(2,0),P(3,0),P(4,0),P(5,0),P(1,0),P(1,1);dn=np.array([0,1.])
        L=[[k5+dn*26+[-12,0],k4+dn*30,k3+dn*24,(k2+k3)/2+dn*2],[k5+dn*58+[-4,4],k4+dn*52,k3+dn*50,k2+dn*40+[16,-6]],[k2+dn*40+[16,-4],k3+dn*64+[6,0],k3+dn*110+[2,0],k3+dn*150+[10,0]]]
        m=d['m'];g=np.random.default_rng(1)
        for q,wd in zip(L,(2,2,3)):
            p=[np.round(art.bez([tuple(x) for x in q],40)).astype(np.int32)];s1=np.zeros(m.shape,np.uint8);s2=s1.copy();s3=s1.copy();cv2.polylines(s1,p,False,1,wd);cv2.polylines(s2,[p[0]+[1,2]],False,1,1);cv2.polylines(s3,[p[0]+[0,-1]],False,1,wd+5);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]+.5
            k=(s3>0)&m&(bb<.45);a[k]=(a[k]*.90).astype(np.uint8);k=(s1>0)&m;a[k]=(a[k]*np.array([.74,.60,.56])).astype(np.uint8);k=(s2>0)&(s1==0)&m;a[k]=np.clip(a[k]*1.0+24,0,255).astype(np.uint8)
        o={'palm':d};print(time.time()-t0,flush=True)
        w,h,ppm=420,420,170.;d=scene(Rv(U_,LAT),wr+U_*.45,h/ppm,w,h,dict(TURN,curl={2:(30,34,20),3:(32,34,22),4:(34,34,22),5:(38,36,22),1:(-2,8,14)},op=(44,-8)),cup=False,lx=-1,aon=14);o['turn']=d
        # ordinary reaching hand, back up
        w,h,ppm=300,420,150.;o['rest']=scene(Rv(U_,-NN+LAT*.3),wr+U_*.45,h/ppm,w,h,dict(FLAT,curl={2:(20,24,14),3:(22,26,16),4:(24,28,16),5:(28,28,16),1:(4,12,12)}),cup=False,lx=-1,aon=12)
        pickle.dump(o,open(OUT+'a/hand.pkl','wb'));H_=lambda d:dict(im=np.pad(d['im'],((0,600-d['im'].shape[0]),(0,0),(0,0))),m=np.pad(d['m'],((0,600-d['im'].shape[0]),(0,0))));show_([H_(v) for v in o.values()],'h.png');print({k:v['jp'] for k,v in o.items()})
    print(time.time()-t0)
