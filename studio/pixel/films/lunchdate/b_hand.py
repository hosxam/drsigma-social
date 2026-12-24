"""his right hand round a tall glass of milk, royal blue shirt cuff ; the same glass standing alone at several levels"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lunchdate')
from bake_ph import *
HERE='/home/claude/px/vid/lunchdate/'
SKN_=(P_['skin'].astype(float)*.72+P_['skindark']*.28).astype(np.uint8)
CUF=hx('080c30 0e164c 18246e 243694 3450b8 4c70d4 6c92e6 94b4f2 bcd2fa e0ecfe ffffff')
MILK=hx('5a6488 8290b0 aab6cc cad4e0 e2e8ec f2f4f2 fbfbf6 fffffa ffffff ffffff ffffff')
GLS=hx('1e4a5c 2e6a7c 4a8c9c 70aeba 98ccd2 bce2e4 d8f0f0 ecf9f8 fafffe ffffff ffffff')
def lay(C,S,ang,mir=-1):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]]);Rz=rotz(ang);f=lambda p:(np.asarray(p)@A.T)@Rz.T
    h=trimesh.Trimesh(f(m.vertices),m.faces[:,::-1] if mir<0 else m.faces,process=False);s=trimesh.Trimesh(f(sl.vertices),sl.faces,process=False);s.fix_normals();O._C['hw']=[('hw',h)];O._C['sl']=[('sl',s)]
def glass(x,y,z,lv,R=.42,H_=1.42):
    r=lambda q:R*(.80+.20*q);mv=lambda m:trimesh.Trimesh(np.asarray(m.vertices)+np.array([x,y,z]),m.faces,process=False);l=max(.07,lv)
    O._C['gb']=[('gb',mv(lathe([(.02,0),(r(0)*.95,0),(r(0),.025),(r(.05),.07)],90,'y')))]
    O._C['mk']=[('mk',mv(lathe([(r(l*.0+.05),.07),(r(l),l*H_)],90,'y')))]
    O._C['mt']=[('mt',mv(lathe([(.001,l*H_-.005),(r(l)*.995,l*H_-.005)],90,'y')))]
    O._C['gu']=[('gu',mv(lathe([(r(l)*1.005,l*H_),(r(1)*1.005,H_-.015),(r(1)*.985,H_),(r(1)*.955,H_-.015),(r(l)*.965,l*H_)],90,'y')))]
L=[('hw','.',SKN_,'skin'),('sl','.',CUF,'bone'),('gb','.',GLS,'cartilage'),('mk','.',MILK,'cartilage'),('mt','.',MILK,'x'),('gu','.',GLS,'cartilage')]
K=dict(w=300,h=250,ext=2.5,cen=(.10,.05,0),yaw=0,pitch=26,aol=.3,edge=.004)
def shot(lv,h=True,aon=24,**k):
    if h:lay({2:(16,62,46),3:(16,64,48),4:(18,64,48),5:(22,60,46),1:(6,14,14)},{2:4,3:1,4:-3,5:-8,1:38},-12)
    glass(-.68,-.52,.56,lv);d=sprite(L if h else L[2:],aon=aon,**dict(K,**k));nm=np.array(d['names']+['']);p=nm[d['pid']];im=d['im'].astype(float)
    P=d['P'];q=(p=='mk')|(p=='gu')|(p=='gb');u=(P[...,0]+.68)/.42                   # wet vertical glints
    g=q&(np.abs(u+.55)<.06)&(P[...,1]>-.42)&(P[...,1]<.75);im[g]=im[g]*.35+np.array([255,255,255])*.65;g=q&(np.abs(u-.62)<.035)&(P[...,1]>-.35)&(P[...,1]<.6);im[g]=im[g]*.55+np.array([255,255,255])*.45
    r=(p=='mk')&(np.abs(P[...,1]+.52-lv*1.42)<.02);im[r]=(176,192,214);b=np.zeros((2,3))
    X=d['pix'](np.array([[-.68,-.52,.56],[-.68,-.52+1.42,.56]]));return dict(im=im.astype(np.uint8),m=d['m'],base=[float(v) for v in(X[0][0],X[1][0])],top=[float(v) for v in(X[0][1],X[1][1])],milk=(p=='mk')|(p=='mt'))
if __name__=='__main__':
    o=dict(hand=shot(.84),hand2=shot(.62),alone={l:shot(l,False) for l in(.84,.62)},empty=shot(.05,False));print(o['hand']['base'],o['hand']['top'])
    pickle.dump(o,open(HERE+'a/hand.pkl','wb'));show([o['hand'],o['hand2'],o['alone'][.84],o['empty']],HERE+'t/hand.png',bg=(230,140,130),k=2)
