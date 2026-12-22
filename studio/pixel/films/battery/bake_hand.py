import sys,os,inspect,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
import skin,hand,numpy as np,cv2,trimesh
src=inspect.getsource(hand.build);ssrc=inspect.getsource(skin.hand_sprite)
def child(b,sq=.80,fat=.030):
    """toddler: shorter, wider, softer"""
    m,r,I=b;u=I['u'];w=I['wr'];S=np.eye(3)-(1-sq)*np.outer(u,u);f=lambda p:(np.asarray(p)-w)@S.T+w
    N=m.vertex_normals.copy();a=(m.vertices-w)@u;fa=fat*(1+.8*np.exp(-((a-.55)/.16)**2)+1.6*np.exp(-((a+.32)/.18)**2)-.9*np.exp(-((a+.02)/.05)**2))
    v=f(m.vertices+N*fa[:,None]);m=trimesh.Trimesh(v,m.faces,process=False);r=trimesh.Trimesh(f(r.vertices),r.faces,process=False)
    I=dict(I);I['jp']={k:[f(p) for p in q] for k,q in I['jp'].items()};I['kn']=[f(p) for p in I['kn']];return m,r,I
def mk(curl,spr,ang,off,ext,w=300,h=300,palm=False,tilt=-14):
    s=src.replace("curl={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};spr={2:5,3:1,4:-3,5:-7,1:0}",f"curl={curl};spr={spr}");assert str(curl) in s
    ns=dict(hand.__dict__);exec(s,ns);q=ssrc.replace('vein*=(','vein*=0*(').replace('np.radians(-14)','np.radians(%f)'%tilt)
    if palm:q=q.replace("m,r,I=build();n=-I['n']","m,r,I=build();n=I['n']")
    ks=dict(skin.__dict__);b=child(ns['build']());ks['build']=lambda:b;exec(q,ks);im,M,pix,I=ks['hand_sprite'](w,h,ang,ext,off)
    return dict(im=im,m=M,tip=np.array(pix(I['jp'][2][3]),float),th=np.array(pix(I['jp'][1][3]),float),pc=np.array(pix((I['kn'][2]+I['wr'])/2),float))
if __name__=='__main__':
    o={}
    o['reach']=mk({2:(8,24,14),3:(10,26,16),4:(14,30,18),5:(16,30,18),1:(4,12,14)},{2:9,3:2,4:-5,5:-12,1:-4},40,(-.25,.0),2.3)
    o['grab']=mk({2:(34,46,26),3:(38,50,30),4:(44,54,32),5:(48,54,32),1:(24,30,26)},{2:2,3:0,4:-2,5:-4,1:-8},40,(-.25,.0),2.3)
    ssrc=ssrc.replace("for o_ in(-.030,-.012,.008,.026) if j==1 else(-.012,.008)","for o_ in(-.012,.012) if j==1 else(.0,)")
    d=mk({2:(16,18,12),3:(15,20,14),4:(18,22,14),5:(22,24,16),1:(8,12,10)},{2:6,3:1,4:-4,5:-11,1:0},76,(-.02,-.10),2.35,w=300,h=420,palm=True,tilt=8);a=d['im'];
    os.chdir('/home/claude/px');from art import bez;os.chdir('/home/claude/px/mesh')
    kx,ky=d['pc']
    for p in([(kx-50,ky-22),(kx-20,ky-34),(kx+12,ky-20),(kx+6,ky+52)],[(kx-46,ky-30),(kx-5,ky-44),(kx+20,ky-30),(kx+58,ky-10)],[(kx-16,ky-62),(kx+4,ky-46),(kx+30,ky-48),(kx+62,ky-42)]):
        q=[np.round(bez(p,20)).astype(np.int32)];cv2.polylines(a,q,False,(196,110,84),2);cv2.polylines(a,[q[0]+1],False,(255,226,200),1)
    o['palm']=d
    pickle.dump(o,open('/home/claude/px/vid/battery/assets_local/hands.pkl','wb'));q=[]
    for d in o.values():
        x=d['im'].copy();x[~d['m']]=(40,60,70)
        for k in('tip','th','pc'):cv2.circle(x,tuple(int(v) for v in d[k]),3,(0,255,0),1)
        q.append(np.pad(x,((0,420-x.shape[0]),(0,0),(0,0))))
    cv2.imwrite('/tmp/bt/h.png',cv2.resize(np.concatenate(q,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
