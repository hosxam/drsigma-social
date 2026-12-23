"""glass boy standing (body 1x, 2x) and head close, layers kept apart"""
from b_head import *
import sys
SB=dict(sc=.60,sx=.86,rroot=(0,0,0),root=(0,0,0),waist=(0,0,0),neck=(2,0,0),shL=(2,0,-13),shR=(2,0,13),elL=(-14,0,0),elR=(-14,0,0))
TIN=np.array([(-.012,.846,.012),(-.022,.853,-.012),(-.036,.862,-.030)])       # inside the brain, tip in the right chamber
TIP=np.array([(-.050,.238,.096),(-.018,.214,.122),(.022,.206,.126),(.046,.180,.126),(.026,.156,.126),(-.012,.160,.126),(-.034,.178,.124)])
def fulltube(P,n=220):
    from scipy.interpolate import splprep,splev
    a=np.concatenate([h2w(P,TIN),tow(P,TH),poser(P)(TB,'c_shirt'),poser(P)(TIP,'c_shirt')]);t,_=splprep(a.T,s=0,k=3);return np.stack(splev(np.linspace(0,1,n),t),1)
def organs(P,cam,w,h):
    L=[]
    for f,rx,pal in(('colon','colon|caecum|flexure','colon'),('sbowel','jejunum|ileum$|ileum_terminal','gut'),('liver','.','liver')):
        for n,m in load(f'hra/{f}.glb'):
            if re.search(rx,n):L.append((trimesh.Trimesh(poser(P)(np.asarray(m.vertices,float),'c_shirt'),m.faces,process=False),None,P_[pal],'x' if f!='sbowel' else 'gloss',f))
    d=render(L,cam,w,h,aon=10,aol=.03,edge=.004,line=(40,6,16));return d['im'],d['m']
if __name__=='__main__':
    import b_head as B
    o={}
    if 'head' in sys.argv:
        B.PZ.update(SB);c=tow(SB,np.array([[0,7.25,.60]]))[0];cam=camera(YA,PI_,1330,c);r=bake(cam,300,520,np.linspace(0,1,11),8);r['tube']=proj(cam,fulltube(SB),300,520)[:,:2].astype(np.float32);pickle.dump(r,open(ME+'a/head.pkl','wb'));print('head',time.time()-t0)
    if 'body' in sys.argv:
        B.PZ.update(SB);r={}
        for k in(1,2):
            cam=camera(36,4,640*k,(0,.262,.02));w,h=300*k,520*k;b=bake(cam,w,h,(.1,.55),6);b['org']=organs(SB,cam,w,h);b['tube']=proj(cam,fulltube(SB),w,h)[:,:2].astype(np.float32);r[k]=b
        pickle.dump(r,open(ME+'a/body.pkl','wb'));print('body',time.time()-t0)
        b=r[2];bg=np.full((1040,600,3),(10,10,28),np.uint8);im=comp(b,0,bg);a,m=b['org'];im[m]=a[m];cv2.polylines(im,[b['tube'].astype(np.int32)],False,(130,250,255),5);cv2.imwrite(ME+'t/b.png',im[...,::-1])
