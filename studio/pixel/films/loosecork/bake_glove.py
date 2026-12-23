"""gloved hands, from the pph hand builder"""
import sys,importlib.util as iu,os
sp=iu.spec_from_file_location('ph','/home/claude/px/vid/pph/bake_hand.py');ph=iu.module_from_spec(sp);sp.loader.exec_module(ph);mk=ph.mk
import pickle,numpy as np,cv2
os.chdir("/home/claude/px")
from art import hx,B8
os.chdir("/home/claude/px/mesh")
D='/home/claude/px/vid/loosecork/'
GL=hx('04302e 08504a 0e6e64 188c7c 2caa94 54c6ac 88dec6 bcf0de e4fcf4 ffffff')
def glove(im,m,ga=.92,off=0.):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.;k=m&(g>.13);h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];o=im.copy();v=np.clip((g-.12)*1.12*ga+off,0,.999);o[k]=GL[np.clip((v*len(GL)+b*.75).astype(int),0,len(GL)-1)][k];return o.astype(np.uint8)
if __name__=='__main__':
    n5=(1,2,3,4,5);O={};H=pickle.load(open('/home/claude/px/vid/pph/assets_local/hands.pkl','rb'));Q=pickle.load(open('/home/claude/px/vid/pph/assets_local/point.pkl','rb'));C=pickle.load(open('/home/claude/px/vid/saltykiss/assets_local/org.pkl','rb'))['doc']
    a=mk({f:ph.mix(0,f) if f>1 else (0,4,8) for f in n5},{2:6,3:1,4:-4,5:-11,1:0},90,(-.15,-.46),2.4,250,360,True,8,n5);O['open']=dict(skin=a['im'],glove=glove(a['im'],a['m']),m=a['m'],wr=a['wr'])
    for n,c2,c3,s2,s3 in(('two',(2,8,4),(4,8,4),-6,5),("hook",(8,24,20),(10,26,22),-6,5)):
        q=mk({2:c2,3:c3,4:(80,95,50),5:(84,95,50),1:(12,34,56)},{2:s2,3:s3,4:0,5:-2,1:-85},90,(-.15,-.47),2.4,250,360,True,8,n5);O[n]=dict(im=glove(q['im'],q['m']),m=q['m'],tips=q['tips'],wr=q['wr'])
    p=Q['point'];O['point']=dict(im=glove(p['im'],p['m']),m=p['m'],tip=p['tip'])
    g=(C['im']@np.array([.3,.59,.11]))/255.;k=C['pid']==0;im=C['im'].copy();z=glove(im,k&C['m']);O['pinch']=dict(im=z,m=C['m'],tip=C['pinch'])
    pickle.dump(O,open(D+'a/hands.pkl','wb'));T=[]
    for n in O:
        d=O[n];x=(d['glove'] if n=='open' else d['im']).copy();x[~d['m']]=(50,40,100);print(n,x.shape,d.get('tip'),d.get('tips'));x=x[:400];T.append(np.pad(x,((0,400-x.shape[0]),(0,4),(0,0))))
    cv2.imwrite(D+'tmp/h.png',np.concatenate(T,1)[...,::-1])
