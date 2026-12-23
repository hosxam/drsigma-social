from bones import *
q=pickle.load(open(A_+'xr0.pkl','rb'));B,S=q['B'],q['S'];h,w=B.shape
S=gf(S,1.2);B=gf(B,.55);r=np.random.default_rng(2);n=gf(r.standard_normal((h,w)),.6);n/=n.std();yy,xx=np.mgrid[0:h,0:w]
# film response: log exposure curve
D_=8.2*S+95*B;v=.035+1.0*(1-np.exp(-D_*.62));v=np.clip(v,0,1)**1.12
v=np.clip((v-.10)/.86,0,1)
lo=gf(v,14);v=np.clip(lo+(v-lo)*1.45,0,1)*.90+.03+.007*np.clip(n,-2,2)
print(np.percentile(v,[1,20,50,80,99]))
pickle.dump(np.clip(v,0,1).astype(np.float32),open(A_+'xr.pkl','wb'))
XP=hx('04060a 0a1018 131c28 1f2c3a 2e3e4e 415365 57697c 6f8194 899aab a5b4c2 c0ccd7 d8e1e8 ecf2f5 fbfdfd')
bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=XP[np.clip(np.floor(np.clip(v,0,.999)*len(XP)+bb*.8),0,len(XP)-1).astype(int)]
cv2.imwrite(D+'p.png',cv2.resize(np.concatenate([im,np.repeat((v*255)[...,None],3,2)],1)[...,::-1].astype(np.uint8),None,fx=2,fy=2,interpolation=0))
