import pickle,numpy as np,cv2,sys
sys.path[:0]=['/home/claude/px/mesh'];from skin import B8
S=int(sys.argv[1]);PN,PA=pickle.load(open('a/pal.pkl','rb'))
b=pickle.load(open(f'a/bg{S}.pkl','rb'));f=pickle.load(open(f'a/fg{S}.pkl','rb'));w=pickle.load(open(f'a/wh{S}.pkl','rb'))
def sh(g):
    h,W=g['v'].shape;bb=np.tile(B8,(h//8+1,W//8+1))[:h,:W];im=PA[g['pid'],np.clip(np.floor(g['v']*11+bb*.8),0,10).astype(int)];im[g['e']]=(20,6,20);return im
im=sh(b);k=f['pid']>0;im[k]=sh(f)[k]
q=w['F'][2];a=sh(q);x0=int(round((w['win'][0]+1.75)*S));y0=int(round((1.95-w['win'][3])*S));k=q['pid']>0;im[y0:y0+a.shape[0],x0:x0+a.shape[1]][k]=a[k]
cv2.imwrite('t/w.png',im[...,::-1].astype(np.uint8))
