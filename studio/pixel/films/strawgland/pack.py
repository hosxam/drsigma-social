from bath import *
SK_=hx('241a3c 40305e 62508a 8874b0 b09cd0 d4c6e8 ecE4f6 fbf8ff ffffff')
r=[];b=[];pl=[]
for i in range(2):
    for j in range(4):
        x,z=(-.5+i)*.052,(-1.5+j)*.046
        m=trimesh.creation.icosphere(4);v=m.vertices*np.array([.0185,.014,.0165])+np.array([x,.004,z]);b.append(trimesh.Trimesh(v,m.faces))
        if (i,j)!=(1,0):m=trimesh.creation.icosphere(4);pl.append(trimesh.Trimesh(m.vertices*np.array([.0125,.0065,.0115])+np.array([x,.0165,z]),m.faces))
SET('q_foil',rbox(-.060,.060,-.001,.004,-.100,.100,.0008,4));SET('q_b',cat(*b));SET('q_t',cat(*pl));SET('q_tab',BX(-1,1,-.03,-.002,-1,1))
hole=lathe([(.0145,.0045),(.0165,.0055),(.0175,.0046)],(.026,.0,-.069));SET('q_h',hole)
tis=grid(lambda u,v:(-.145+.12*u+.012*np.sin(v*9),.004+.030*abs(np.sin(u*7+v*5))*np.sin(3.14*u)*np.sin(3.14*v)+.006*np.sin(v*17+u*9),.05+.13*v+.012*np.sin(u*8)),70,70);SET('q_ti',tis)
c=dict(yaw=-18,pitch=58,ext=.34,cen=(.0,.01,-.01),w=300,h=520)
d=sprite([('q_tab','.',P2['walnut'],'bone'),('q_foil','.',P_['cart'] if 0 else hx('2a3040 485068 6c7690 949eb4 b8c0d0 d6dce6 eef2f6 ffffff'),'cartilage'),('q_b','.',hx('3a2a52 5e4a7e 8a74a8 b4a0cc d6c8e6 eee6f6 fcfaff ffffff'),'cartilage'),('q_t','.',hx('5a4a5e 8e8092 beb2c0 e0d8e0 f4f0f4 ffffff'),'cartilage'),('q_ti','.',CER,'bone')],aol=.03,aon=18,edge=.0012,**c)
im=d['im'].astype(float);X=d['P'];N_=np.array(d['names']+[''])[d['pid']];k=N_=='q_tab';im[k]*=(1+.10*np.sin(X[...,2]*260+3*np.sin(X[...,0]*22))[k])[:,None];f=np.clip(1.25-np.hypot(X[...,0]+.10,X[...,2]+.1)/.26,.55,1.2)[...,None];im=np.clip(im*(np.array([.80,.72,.92])+.35*(f-.6)*np.array([1.4,1.,.4])),0,255).astype(np.uint8)
h=[float(np.ravel(a)[0]) for a in d['pix'](np.array((.026,.008,-.069)))];pickle.dump(dict(im=im,hole=h),open(HERE+'a/pack.pkl','wb'));cv2.imwrite(HERE+'w/pack.png',im[...,::-1]);print(h)
