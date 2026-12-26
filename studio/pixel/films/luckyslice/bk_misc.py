"""the shelf with two cartons, the sharps bin, clipboard; nurse and tomorrow's colleague close; hand with pen and claw hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/luckyslice');T='q' in sys.argv;an=4 if T else 14
HERE='/home/claude/px/vid/luckyslice/'
import pickle,time
def prop():
    from geo import hx,render,camera,proj,rbox,cyl,cat,grid,BX,np,cv2,lp,trimesh,ball
    PL=dict(wd=hx('1c1230 2e1c46 42285c 583672 6e4888 86609e a07cb4 ba9cca d2bedc e8dcee f8f4fc'),sh=hx('241a10 3e2c1c 5c432c 7a5c40 987858 b49474 ceb092 e0c8ae eeDCc8 f8eee0 fffaf4'.lower()),wt=hx('48404e 665e6e 867e8e a69eac c2bcc6 d8d4da e8e6ea f4f2f4 fcfcfc ffffff ffffff'),mg=hx('30042a 500a44 761460 9c227c c03a98 d85cb0 ea84c6 f4aada facEEa fde8f6 fffafe'.lower()),
      ye=hx('4a2c00 6e4600 966400 be8604 dea414 f0be30 fad458 fee488 fff0b4 fff8da fffef4'),rd=hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff'),dk=hx('04040a 08080e 0c0c14 12121c 1a1a26 222230 2c2c3c 383848 464658 58586a 6c6c80'),br=hx('0a1830 122648 1c3864 284e84 3866a4 5082c0 70a0d6 96bce6 bcd6f2 deecfa f8fcff'))
    o={};cam=camera(-14,12,118,(0,0,0));W,Hh,D=.98,1.12,.6
    def box(x,y):return [(rbox(x-W/2,x+W/2,y,y+Hh,-D/2,D/2,.03,4),None,PL['wt'],'x','bx'),(cat(rbox(x-W/2-.006,x+W/2+.006,y+.10,y+.34,-D/2-.006,D/2+.006,.02,4),rbox(x-W/2-.006,x+W/2+.006,y+.98,y+1.05,-D/2-.006,D/2+.006,.02,4)),None,PL['mg'],'x','bd')]
    y0,y1=-.78,.94
    room=[(BX(-4,4,-4,4,-1.0,-.9),None,PL['wd'],'wall','bk'),(cat(rbox(-4,4,y0-.12,y0,-.9,.62,.03,3),rbox(-4,4,y1-.12,y1,-.9,.62,.03,3),rbox(-4,4,y0-2.0,y0-1.88,-.9,.62,.03,3)),None,PL['sh'],'wood3','sh'),(cat(rbox(-4,4,y0-.11,y0-.01,.62,.66,.01,2),rbox(-4,4,y1-.11,y1-.01,.62,.66,.01,2)),None,PL['br'],'gloss','ed')]
    def R(p,c=cam,w=300,h=520,**k):d=render(p,c,w,h,aon=an,aol=.35,edge=.03,line=(24,8,30),**k);return d
    xa,xb=-.53,.53;q=lambda x,y:proj(cam,np.array([(x-W/2+.02,y+Hh-.02,D/2),(x+W/2-.02,y+Hh-.02,D/2),(x+W/2-.02,y+.02,D/2),(x-W/2+.02,y+.02,D/2)]))[:,:2]
    for k,L in(('ab',[(xa,y0),(xb,y0)]),('a',[(xa,y0)]),('ab2',[(xa,y0),(xb-.12,y1)])):d=R(sum([box(*l) for l in L],[])+room);o[k]=d['im'];o['q'+k]=[q(*l) for l in L]
    d=R(box(xb,y0));o['b']=(d['im'],d['m'])
    d=R([(rbox(-.80,.80,-1.3,.80,-.5,.5,.10,4),None,PL['ye'],'gloss','bin'),(cat(rbox(-.86,.86,.78,.98,-.56,.56,.06,4)),None,PL['rd'],'gloss','lid'),(BX(-.52,.52,.97,.985,-.24,.26),None,PL['dk'],'flatc','hole')],camera(-16,24,118,(0,-.35,0)));o['bin']=(d['im'],d['m'])
    d=R([(rbox(-.80,.80,-1.3,.80,-.5,.5,.10,4),None,PL['ye'],'gloss','bin'),(cat(rbox(-.86,.86,.78,.98,-.56,.56,.06,4)),None,PL['rd'],'gloss','lid')],camera(-16,24,118,(0,-.35,0)));o['binq']=proj(camera(-16,24,118,(0,-.35,0)),np.array([(-.52,.985,-.24),(.52,.985,-.24),(.52,.985,.26),(-.52,.985,.26),(-.45,.45,.5),(.45,.45,.5),(.45,-.45,.5),(-.45,-.45,.5)]))[:,:2]
    d=R([(rbox(-1.02,1.02,-1.55,1.45,-.06,0,.04,4),None,PL['br'],'wood','brd'),(rbox(-.92,.92,-1.45,1.25,.0,.03,.01,3),None,PL['wt'],'x','pap'),(cat(rbox(-.36,.36,1.18,1.42,.0,.12,.03,3),cyl((-.30,1.44,.08),(.30,1.44,.08),.05,20)),None,PL['wd'],'gloss','clip')],camera(-7,9,122,(0,-.1,0)));o['pad']=(d['im'],d['m']);o['padq']=proj(camera(-7,9,122,(0,-.1,0)),np.array([(-.90,1.10,.03),(.90,1.10,.03),(.90,-1.43,.03),(-.90,-1.43,.03)]))[:,:2]
    pickle.dump(o,open(HERE+'a/prop.pkl','wb'));f=lambda q:np.where(q[1][...,None],q[0],np.array([20,60,70],np.uint8));cv2.imwrite(HERE+'t/prop.png',np.hstack([o['ab'],o['a'],o['ab2'],f(o['bin']),f(o['pad'])]).astype(np.uint8)[...,::-1])
def face():
    import bk_face as F;from bk_face import hx,bust,looks,SK,SKA,np,cv2
    BER=hx('2a0420 440a34 641448 86225e a83a76 c2568c d67aa4 e69ebc f2c0d2 fadee8 fff4f8');WHT=F.COAT;NAV=hx('04081c 0a1230 121e48 1c2e64 2a4280 3c5a9c 5678b6 7a98cc a2b8de ccd8ee f2f6fc');SLT=hx('0a1418 14242a 20383e 2e4e54 40686c 588484 74a09c 96bab2 bad2ca dce8e2 f8fcfa');GRN=hx('061c10 0c301c 144a2c 1e663e 2e8452 48a06c 6aba8a 94d2ac bee6cc e0f4e6 f8fdfa')
    n=5 if T else 16;o={}
    b=bust(SKA,BER,WHT,BER,n,yaw=8,pitch=1,ext=.40,cen=(-.004,.716,0));o['n']=dict(m=b['m'],L=looks(b,[dict(o=.95,worry=.5),dict(o=.95,worry=.5,gaze=(-.34,-.06)),dict(o=.95,worry=.5,gaze=(.34,-.06)),dict(o=.60,worry=.9,gaze=(.30,-.10)),dict(o=1.1,worry=1.,gaze=(.30,-.06)),dict(o=.05,worry=.2,sw=.4),dict(o=.8,worry=0.,smile=.5),dict(o=.05,worry=.3)]))
    b=bust(SK,SLT,GRN,SLT,n,yaw=-9,pitch=2,ext=.42,cen=(-.004,.712,0));o['t']=dict(m=b['m'],L=looks(b,[dict(o=.42,worry=.7,gaze=(.1,-.16),pale=.35),dict(o=.24,worry=.7,gaze=(.1,-.2),pale=.35),dict(o=.05,worry=.6,pale=.35)]))
    pickle.dump(o,open(HERE+'a/face.pkl','wb'));I=[]
    for k,i in(('n',0),('n',1),('n',3),('n',4),('n',5),('n',6),('t',0),('t',2)):a=o[k]['L'][i].copy();a[~o[k]['m']]=(40,80,110);I.append(a)
    cv2.imwrite(HERE+'t/face.png',np.hstack(I)[...,::-1])
def hand():
    import hnd;from hnd import hx,shot,P_,np,CL,show
    def g(sk,slv,*a,**k):hnd.BRN=(P_['skin'].astype(float)*sk+P_['skindark']*(1-sk)).astype(np.uint8);hnd.SLV=hx(slv);return shot(*a,aon=an,**k)
    WH='2a3450 46506e 646e8c 828ca6 a0a8be bcc4d4 d4dae6 e6eaf2 f4f6fa ffffff ffffff';GR='061c10 0c301c 144a2c 1e663e 2e8452 48a06c 6aba8a 94d2ac bee6cc e0f4e6 f8fdfa'
    PIN=({2:(38,48,26),3:(46,52,28),4:(52,56,30),5:(56,58,30),1:(-6,26,24)},{2:9,3:2,4:-3,5:-8,1:-32});o={}
    o['pen']=g(.6,WH,*PIN,mir=-1,yaw=180,w=420,h=380,ext=2.85,cen=(.35,.0,0),pitch=30,roll=75);kw=dict(yaw=180,w=300,h=460,ext=3.6,cen=(0,.0,0),pitch=-8,roll=180)
    o['cl']=[g(.6,WH,*CL(q),**kw) for q in(0,1.)];o['cg']=[g(.9,GR,*CL(q),**kw) for q in(0,1.)]
    pickle.dump(o,open(HERE+'a/hand.pkl','wb'));print(o['pen']['J'][1][-1],o['pen']['J'][2][-1],{k:v[-1] for k,v in o['cl'][1]['J'].items()});show([o['pen'],o['cl'][0],o['cl'][1],o['cg'][1]],HERE+'t/h.png',bg=(20,40,48),k=1)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k in globals() and k!='q':globals()[k]()
