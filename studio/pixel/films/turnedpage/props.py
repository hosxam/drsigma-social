"""thermometer stick, phone on a tray, urine pot, the hand that turns the page"""
from ward import *
import hands as HD,organ as O
HD.SLV=hx('30384a 4a5468 68748a 8894a8 a6b0c2 c0c8d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff');HD.BRN=SKM
PLP=[((-1.2,1.6,2.),2.6,.35)]
def solo(ps,cam,w=300,h=520,aon=20,gain=1.):
    d=render(ps,cam,w=w,h=h,aon=aon,aol=.25,edge=.012,pls=PLP);a=pal_(d,.12+.74*d['v']+.22*np.minimum(d['PL'][0]*1.2,1))*gain;a[d['e']]=(12,10,22);return np.clip(a,0,255).astype(np.uint8),d
def cap(a,b,r):return cat(cyl(a,b,r,40),ball(a,r),ball(b,r))
o={}
# thermometer: 1.0 long, lies along x, tip to the left
c0=camera(-10,24,250,(0,0,0));body=rbox(-.26,.62,-.115,.115,-.07,.05,.055,5);v=np.asarray(body.vertices).copy();k=np.clip((-.02-v[:,0])/.24,0,1);v[:,1]*=1-.55*k;v[:,2]*=1-.25*k;body=trimesh.Trimesh(v,body.faces,process=False)
ps=[(body,None,PL_['linen'],'gloss','b'),(cat(cyl((-.60,0,-.01),(-.25,0,-.01),.036,30),),None,PL_['linen'],'gloss','n'),(cat(cyl((-.68,0,-.01),(-.60,0,-.01),.032,30),ball((-.68,0,-.01),.032)),None,PL_['sea']*0+hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff'),'gloss','t'),(rbox(-.02,.40,-.080,.080,.03,.056,.02,3),None,P2['dark'],'gloss','f'),(BX(.0,.38,-.065,.065,.05,.0575),None,P2['dark'],'x','lcd'),(cyl((.51,0,.03),(.51,0,.062),.045,30),None,PL_['coral'],'gloss','btn')]
im,d=solo(ps,c0,440,300);o['therm']=dict(im=im,m=d['m'],q=proj(c0,np.array([(.0,.065,.0575),(.38,.065,.0575),(.38,-.065,.0575),(.0,-.065,.0575)]),440,300)[:,:2],tip=proj(c0,np.array([(-.68,0,0)]),440,300)[0,:2])
# phone lying on a folded blue towel in a steel tray
c1=camera(-14,52,300,(0,.02,0));tw=grid(lambda u,v:(lp(-.36,.36,u),.012+.010*math.sin(u*21+v*9)+.006*math.sin(v*38+u*8)+.02*max(0,1-abs(2*u-1)**6)*max(0,1-abs(2*v-1)**6),lp(-.62,.62,v)),90,120)
tray=cat(rbox(-.50,.50,-.05,-.02,-.80,.80,.012,3),rbox(-.52,-.48,-.05,.04,-.82,.82,.015,3),rbox(.48,.52,-.05,.04,-.82,.82,.015,3),rbox(-.52,.52,-.05,.04,-.82,-.78,.015,3),rbox(-.52,.52,-.05,.04,.78,.82,.015,3));STL=hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff')
bg=[(BX(-3,3,-.12,-.10,-3,3),None,V_['dado'],'wall','tb'),(tray,None,STL,'gloss','tray'),(tw,None,V_['navy'],'cloth','tw')];im,d=solo(bg,c1);o['tray']=im
ph=[(rbox(-.205,.205,.04,.085,-.40,.40,.03,5),None,P2['dark'],'gloss','p'),(BX(-.18,.18,.0855,.0865,-.355,.355),None,P2['dark'],'x','s')];im,d=solo(ph,c1,300,520);o['phone']=dict(im=im,m=d['m'],q=proj(c1,np.array([(-.18,.0865,-.355),(.18,.0865,-.355),(.18,.0865,.355),(-.18,.0865,.355)]))[:,:2])
# urine pot
c2=camera(0,14,300,(0,.18,0));AMB=hx('3a1c02 6a3a06 9c600c c88a18 e6b030 f6cc52 fce07c fef0ac fffad8 ffffff ffffff')
pot=[(lathe([(.001,0),(.15,0),(.165,.02),(.18,.20),(.001,.20)],60),None,AMB,'gloss','u'),(lathe([(.181,.20),(.186,.34),(.180,.34),(.176,.205),(.001,.205)],60),None,hx('5a6a80 7688a0 94a6ba b0c0d0 c8d4e0 dce6ee eaf2f6 f6fafc ffffff ffffff ffffff'),'gloss','g'),(lathe([(.001,.34),(.198,.34),(.202,.35),(.202,.41),(.194,.42),(.001,.42)],60),None,PL_['coral'],'gloss','c'),(cat(*[BX(.20*math.sin(a)-.004,.20*math.sin(a)+.004,.35,.41,.202*math.cos(a)-.004,.202*math.cos(a)+.006) for a in np.linspace(-1.5,1.5,22)]),None,PL_['coral'],'x','rg')];im,d=solo(pot,c2,160,170);o['pot']=dict(im=im,m=d['m'])
# hand pinching the page corner
q=HD.shot({2:(40,50,20),3:(48,54,24),4:(54,56,26),5:(60,58,26),1:(32,36,36)},{2:4,3:1,4:-3,5:-8,1:-30},mir=1,yaw=80,pitch=2,roll=48,w=300,h=300,ext=3.0,cen=(0,-.05,0),aon=18);o['hand']=q
pickle.dump(o,open(A_+'props.pkl','wb'));print(o['therm']['q'],o['phone']['q'],q['J'][2][3],q['J'][1][3])
b=np.zeros((520,300*5+440,3),np.uint8)+np.array([90,70,60],np.uint8);X=0
for a,m in((o['therm']['im'],o['therm']['m']),(o['tray'],None),(o['phone']['im'],o['phone']['m']),(o['pot']['im'],o['pot']['m']),(q['im'],q['m'])):
    m=np.ones(a.shape[:2],bool) if m is None else m;b[:a.shape[0],X:X+a.shape[1]][m]=a[m];X+=a.shape[1]
cv2.imwrite(HERE+'t/pr.png',b[...,::-1])
