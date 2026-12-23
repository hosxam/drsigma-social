import sys;sys.path.insert(0,'/home/claude/px/vid/doorframe')
import geope
from geope import *
A_='/home/claude/px/vid/doorframe/a/'
SKD_=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
o={}
L=[]
for c in np.linspace(0,1,6):
    m,I=hand({2:(2+30*c,6+34*c,4+18*c),3:(62,88,50),4:(66,90,50),5:(70,88,50),1:(-8,30,40)},{2:2,3:1,4:-2,5:-4,1:0});n=I['n'];u=I['u'];s=-1 if len(sys.argv)<2 else int(sys.argv[1]);R0=np.stack([np.cross(u,s*n),u,s*n]);R0/=np.linalg.norm(R0,axis=1,keepdims=True);v=(np.asarray(m.vertices)-I['wr'])@R0.T;q=trimesh.Trimesh(v,m.faces,process=False)
    if q.volume<0:q.invert()
    if len(L)==0:t=v[v[:,1].argmax()]
    q.export(D+'fing.glb');O._C.pop(D+'fing.glb',None);d=sprite([(D+'fing.glb','.',SKD_,'skin')],220,420,ext=2.5,cen=(t[0]+.05,t[1]-1.12,0),yaw=0,pitch=0,aon=14,aol=.12,edge=.0045);L.append(dict(im=d['im'],m=d['m']))
o['fing']=L
from house import *
cam=camera(-10,8,900,(0,0,0))
def rnd(P,w=300,h=420,cam=cam):
    d=render(P,cam,w=w,h=h,aon=16,aol=.05,edge=.004,pls=[((-.5,.6,.9),1.6,.2)]);e=d['e'];a=pal_(d,.10+.80*d['v']+.10*np.minimum(d['PL'][0],1));a[e]=a[e]*.12+np.array([10,6,16]);return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],nm=np.array(d['names']+[''])[d['pid']],A=d['A'],v=d['v'])
SER=hx('4a2a08 744410 a0661a c48a2c dcac48 eec86a f8dc90 fdecb8 fff8dc ffffff ffffff')
tb=[(lathe([(.001,-.175),(.018,-.170),(.026,-.155),(.029,-.13),(.029,-.02)],36),None,hx('3a0610 5c0a16 86101e ac1a28 c62c34 da4844 ea6c5a f69a80 fcc4ae ffe6da ffffff'),'gloss','blood'),(lathe([(.029,-.02),(.029,.075)],36),None,SER,'gloss','serum'),(lathe([(.030,.075),(.030,.125)],36),None,PC['glass'][3:].tolist() and np.vstack([PC['glass'][3:],np.full((3,3),255)]),'gloss','glass'),(lathe([(.001,.185),(.030,.185),(.036,.178),(.036,.118),(.030,.112)],36),None,PC['yel'],'gloss','cap'),(lathe([(.0302,-.115),(.0302,.035)],36),None,IVO,'x','lab')]
q=rnd(tb);k=q['nm']=='lab';th=np.arctan2(q['A'][...,0],q['A'][...,2]);y=q['A'][...,1]
r=np.random.default_rng(2);bars=np.repeat(r.random(60)<.5,2);b=k&(y<-.045)&(y>-.085)&bars[((th+2)*28).astype(int)%120];q['im'][b]=(40,34,46);b=k&((np.abs(y-.026)<.004));q['im'][b]=(30,120,90)
o['tube']=dict(im=q['im'],m=q['m'])
pl=lathe([(.001,-.016),(.040,-.016),(.050,-.010),(.050,.010),(.040,.016),(.001,.017)],48);q=rnd([(pl,None,PC['white'],'gloss','pill'),(BX(-.040,.040,.0160,.0175,-.0016,.0016),None,PC['grey'],'x','l')],200,160,camera(-20,38,1500,(0,0,0)));o['pill']=dict(im=q['im'],m=q['m'])
ph=[(rbox(-.082,.082,-.165,.165,-.010,.010,.010,5),None,PC['navy'],'gloss','ph'),(rbox(-.074,.074,-.155,.155,.004,.0112,.004,4),None,PC['tyre'],'x','scr')];q=rnd(ph,240,420,camera(0,0,1150,(0,0,0)));o['phone']=dict(im=q['im'],m=q['m'],scr=q['nm']=='scr')
pickle.dump(o,open(A_+'prop.pkl','wb'));show([o['fing'][0],o['fing'][5],o['tube'],o['pill'],o['phone']],D+'../t.png',k=1.5)
