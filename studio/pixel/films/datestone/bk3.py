"""see-through legs of the man (skin, clothes outline, real bones, long nerve): both from the front, one foot from the inner side"""
exec(open('/home/claude/px/vid/datestone/bk_leg2.py').read().split("if __name__=='__main__' and 'mesh'")[0])
E_=organ;TR=BD.trousers(-.775,.012,.004);sh=BD.shell(lambda c:(BD.isarm(c)&(c[:,1]>.33))|(~BD.isarm(c)&(c[:,1]>-.01)),.016,6)
organ._C['body']=[('body',trimesh.util.concatenate([TR,sh]))]
q='q' in sys.argv
wide=bake(300,520,340,(.0,-.42,0),True,8);print('w',time.time()-t0,flush=True)
feet=bake(300,520,470,(.0,-.70,0),True,8);print('f',time.time()-t0,flush=True)
# side: no pointing of the foot
S1=spl([(.188,-.30,-.058),(.196,-.45,-.052),(.197,-.58,-.050),(.197,-.68,-.052),(.196,-.76,-.050)]+[tuple(mf(p)) for p in((.203,-.815,-.020),(.206,-.842,.010),(.208,-.852,.045),(.206,-.858,.085),(.204,-.866,.118),(.204,-.8745,.136))],300)
S2=[spl([tuple(S1[i0])]+[tuple(mf(p)) for p in pts],60) for i0,pts in((222,((.225,-.858,.06),(.236,-.864,.11),(.240,-.868,.16))),(246,((.206,-.858,.10),(.200,-.866,.150),(.204,-.868,.190))))]
E_._C['s1']=[('s1',RN(S1,.0056,.0032))];E_._C['s2']=[('s2',RN(p,.0024,.0015)) for p in S2]
def side(w,h,ppm,cen):
    L=dict(w=w,h=h,ext=h/ppm,cen=cen,yaw=90,pitch=0);o={}
    left=lambda v,n:np.where((np.asarray(v)[:,:1]<.02),np.array([[9.,9,9]]),v) if n=='body' else v
    T=BD.trousers(-.70,.012,.004);tv=np.asarray(T.vertices);tf=np.asarray(T.faces);tf=tf[(tv[tf][:,:,0].mean(1)>.04)&(tv[tf][:,:,1].mean(1)<-.18)];E_._C['tl']=[('tl',trimesh.Trimesh(tv,tf,process=False))]
    lo=E_._load
    skm=cutm(SK,sv,lambda c:(c[:,0]>.03)&(c[:,1]<CUT+.03)&False);ft=G.FT;E_._C['fs']=[('fs',trimesh.util.concatenate([foot,cutm(SK,sv,lambda c:(c[:,0]>.03)&(c[:,1]<-.2)&(c[:,1]>CUT))]))]
    # keep left bones only
    kl=[(n,cutm(m,np.asarray(m.vertices),lambda c:c[:,0]>.02)) for n,m in kn if (np.asarray(m.vertices)[:,0]>.02).any()];E_._C['kl']=[(n,m) for n,m in kl if len(m.faces)]
    def go(yaw):
        L['yaw']=yaw;return sprite([('fs','.','skin','x')],aon=1,edge=.03,**L)
    d=go(90);n0=d
    sk=pk(d);z=sk['z'].astype(float);gy,gx=np.gradient(gf(np.where(sk['m'],z,z[sk['m']].min()),1.2)*ppm);o['rim']=np.clip(np.hypot(gx,gy)/2.6,0,1).astype(np.float32)*sk['m'];o['sm']=sk['m'];o['sz']=sk['z']
    o['bone']=pk(sprite([('kl','.',BONE,'bone'),('fb','.',BONE,'bone')],aon=10,aol=.04,**L));o['n1']=pk(sprite([('s2','.',NRV,'tube'),('s1','.',NRV,'tube')],aon=10,edge=.02,**L))
    V=o['bone']['view'];px=lambda P:(lambda q:np.stack([q[:,0]*ppm+w/2,h/2-q[:,1]*ppm],1))((P-V['c'])@V['R'].T);o['p1']=px(S1);o['pt']=[px(p) for p in S2];return o
sd_=side(300,520,820,(.22,-.66,.020));print('s',time.time()-t0,flush=True)

for o_,r_ in((wide,13),(feet,16)):
    from scipy.ndimage import distance_transform_edt as edt;o_['rim']=o_['rim']*(edt(np.pad(o_['sm'],1,mode='edge'))[1:-1,1:-1]<r_)
sd_['n2']=dict(m=np.zeros((520,300),bool),im=np.zeros((520,300,3),np.uint8));print(sd_['p1'][[0,-1]])
pickle.dump(dict(wide=wide,feet=feet,side=sd_),open(D+'legs.pkl','wb'))
cv2.imwrite(D+'../t/legs.png',cv2.resize(np.concatenate([comp(wide),comp(feet),comp(sd_)],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
