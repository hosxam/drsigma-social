"""glass boy with spleen and liver in place, big spleen, big liver, lavender blood tube, tablets"""
from bk_cell import *
import re
GH=hx('031c22 06343c 0c5058 187078 2c969a 5cc0bc a8ecdf effffa')
def ghost():
    import organ as O;os.chdir('/home/claude/px/mesh');P=dict(STP,neck=(-2,0,0),waist=(0,0,0),shL=(4,0,-10),shR=(4,0,10));P1=ks0(P);f=poser(P1);cam=camera(0,2,470,tuple(f(np.array([[0,.50,.03]]*2),'h_shirt')[0]));o={}
    d=nshot(P,cam,lid=OP,aon=AO);o['real']=grab(d,KEEP);g=(d['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(66,38))[:520,:300];im=GH[np.clip(np.floor(np.clip(g*.42+.03,0,.99)*8+b*.9),0,7).astype(int)].astype(np.uint8);im[d['e']]=(110,226,214);m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(170,255,240);o['g']=grab(dict(d,im=im))
    for n,fn,pal in(('sp','spleen',O.P_['spleen']),('li','liver',O.P_['liver'])):
        L=[]
        for q,m in O._load(fn):v=np.asarray(m.vertices);L.append((trimesh.Trimesh(f(v,'h_shirt'),m.faces,process=False),v,pal,'x',n))
        k=render(L,cam,aon=AO,aol=.05,edge=.01);o[n]=grab(k);ys,xs=np.nonzero(k['m']);o[n+'c']=(float(xs.mean()),float(ys.mean()));print(n,o[n+'c'])
    W1('ghost',o);show_([o['real'],[o['g'],o['li'],o['sp']]],'ghost',(6,20,40))
def org():
    import organ as O;os.chdir('/home/claude/px/mesh');SPL=hx('12041c 260a34 3c1250 56206e 72328c 8e48a6 a862bc c082ce d8a8e0 eed0f0 fff4ff');o={}
    s=O.sprite([('spleen','.',SPL,'lobe')],w=300,h=400,ext=.155,cen=(.080,.370,-.03),yaw=8,pitch=4,aon=AO);l=O.sprite([('liver','.','liver','lobe')],w=300,h=300,ext=.27,cen=(-.02,.36,.02),yaw=-6,pitch=6,aon=AO);o['sp']=grab(s);o['li']=grab(l);W1('org',o);show_([o['sp'],o['li']],'org',(8,30,50))
def misc():
    exec(open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().split("\no=")[0].split("\no={}")[0],globals());t1=globals();o={}
    P['lav']=hx('1c0c34 341a58 50307e 6e4aa2 8c68c0 aa8ad8 c6aeea dfd0f7 f2ebfd ffffff ffffff');P['bld']=hx('1c0408 380810 5c0e1a 841826 a82834 c43e46 da5e60 ea8682 f6b0a8 fcd8d0 ffffff');P['mint']=hx('04281c 0a4632 126a4c 1e8e68 34b286 5ed0a4 92e6c2 c4f6de ecfff6 ffffff ffffff')
    body=lathe([(.001,-1.0),(.10,-.98),(.17,-.92),(.19,-.84),(.19,.62),(.17,.62)],50,'y');bl=lathe([(.001,-.96),(.09,-.94),(.15,-.88),(.165,-.82),(.165,.22),(.001,.22)],50,'y')
    def cap():return lathe([(.001,.98),(.19,.98),(.24,.94),(.25,.64),(.23,.60),(.001,.60)],50,'y')
    a=shot([(body,'clear','cartilage')],w=130,h=440,ext=2.2,pitch=6);b=shot([(bl,'bld','cartilage')],w=130,h=440,ext=2.2,pitch=6);c=shot([(cap(),'lav','cartilage')],w=130,h=440,ext=2.2,pitch=6);im=a['im'].copy();
    bbn=np.tile(B8+.5,(60,20))[:440,:130];k=b['m']&(bbn<.86);im[k]=b['im'][k];im[c['m']]=c['im'][c['m']];m=a['m']|c['m'];o['tube']=dict(im=im,m=m);o['tubee']=dict(im=np.where(c['m'][...,None],c['im'],a['im']),m=m)
    for i in range(10):
        a_=i*36;R=(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1.]]))(math.cos(math.radians(a_)),math.sin(math.radians(a_)))
    q=shot([(m_,{'mag':'mint'}.get(p,p),s) for m_,p,s in strip(None)],w=230,h=180,ext=1.4,yaw=-14,pitch=26,edge=.004);o['strip']=dict(im=q['im'],m=q['m'])
    q=shot([(T(box(1.5,.86,.42,r=.04)),'white','cartilage'),(T(box(1.504,.24,.424,r=.03),0,-.24,0),'mint','x')],w=230,h=170,ext=1.35,yaw=-20,pitch=18,edge=.004);o['box']=dict(im=q['im'],m=q['m'])
    cp=lambda s:T(lathe([(.001,.62)]+[(.24*math.sin(a),.38+.24*math.cos(a)) for a in np.linspace(.15,np.pi/2,12)]+[(.24,.0)],40,'y'),s=(1,s,1))
    q=shot([(T(cp(1),R=(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1.]]))(.5,.866)),'red','cartilage'),(T(cp(-1),R=(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1.]]))(.5,.866)),'white','cartilage')],w=110,h=110,ext=1.5);o['cap']=dict(im=q['im'],m=q['m'])
    pickle.dump(o,open(HE_+'a/misc.pkl','wb'));C=np.full((450,900,3),(20,60,90),np.uint8);x=5
    for q in o.values():h,w=q['m'].shape;C[5:5+h,x:x+w][q['m']]=q['im'][q['m']];x+=w+8 if x+w+240<900 else 0
    cv2.imwrite(HE_+'t/misc.png',C[...,::-1]);print('misc')
HE_='/home/claude/px/vid/noshield/'
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
