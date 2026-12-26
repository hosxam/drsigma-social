"""wall oxygen valve with its ball tube, hands (turning, reaching), monitor case, gas analyser, sample syringe, glass of tea in her hand"""
import sys,math;sys.path.insert(0,'/home/claude/px/vid/fullmask')
from bk_her import *
T='t' in sys.argv;AO=6 if T else 18
_n=[0]
def rend(L,w,h,ext,cen=(0,0,0),yaw=0,pitch=0,edge=.012,**k):
    LY=[]
    for m,p,s in L:_n[0]+=1;n='z%d'%_n[0];O._C[n]=[(n,m)];LY.append((n,'.',p,s))
    d=O.sprite(LY,w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=AO,aol=.03,edge=edge,**k);return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),pix=lambda q:tuple(float(x[0]) for x in d['pix'](np.array([q],float))))
def lathe(P,n=64,at=(0,0,0),ax='y'):
    P=np.array(P,float);th=np.linspace(0,2*np.pi,n,endpoint=False);L=[np.stack([p[0]*np.sin(th),np.full(n,p[1]),p[0]*np.cos(th)],1) for p in P];m=loft(L);v=m.vertices
    if ax=='z':v=np.stack([v[:,0],-v[:,2],v[:,1]],1)
    m=trimesh.Trimesh(v+np.array(at),m.faces,process=False);m.fix_normals();return m
def rbox(x0,x1,y0,y1,z0,z1,r):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(5):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
STL=hx('1a1e2c 30384c 4c566e 6c7890 8e9ab0 b0bacc ced6e2 e6ebf2 f8fafd ffffff ffffff');CRM=hx('4a4038 6e6256 948878 b6aa98 d2c8b6 e6decc f2ecde faf6ec fffdf8 ffffff ffffff');RDK=hx('2e0612 540c20 80162e aa243c cc3e4e e2646a f0928e fabcb4 fee0da ffffff');DRK=hx('060810 0e121e 182030 243044 34445c 485a76 627692 8296b0 aabcd0 d6e2ee ffffff');GLS=hx('163a44 285a66 44808c 6ca6b0 9ccad0 c8e8ea f0fcfc ffffff');TEAG=hx('3a1004 641e06 8e320a b44c12 d06a20 e48a38 f2ac60 facc92 fee6c4 ffffff');S2=hx('240e0c 451c16 6a2e20 8e462e ac6242 c48058 da9e76 ecbc98 f8d8bc feeedc ffffff')
def knob(a):
    th=np.linspace(0,2*np.pi,96,endpoint=False);rr=1+.075*np.sign(np.sin(th*8))*np.abs(np.sin(th*8))**.5;L=[]
    for r,z in((.0255,.0),(.0265,.004),(.0265,.020),(.0245,.0245),(.018,.026),(.0001,.0265)):q=rr if r>.02 else 1.;L.append(np.stack([r*q*np.sin(th),r*q*np.cos(th),np.full(96,z)],1))
    k=loft(L);p=rbox(-.0024,.0024,.006,.0225,.0245,.0285,.001);R=nview(0,0,-a);f=lambda m:trimesh.Trimesh(m.vertices@R.T+np.array([0,0,.012]),m.faces,process=False);return [(f(k),RDK,'cartilage'),(f(p),CRM,'x')]
def valve(a,big=False):
    """valve plate, knob, ball tube above"""
    L=[(rbox(-.042,.042,-.044,.044,-.006,.010,.008),STL,'cartilage'),(lathe([(.0001,.0105),(.036,.0105),(.0365,.0115),(.0375,.0105)],64,ax='z'),CRM,'x')]+knob(a)+[(rbox(-.017,.017,.044,.056,-.004,.018,.004),STL,'cartilage'),(lathe([(.013,.056),(.0135,.060),(.0135,.150),(.012,.156),(.0001,.158)],40,(0,0,.006)),GLS,'cartilage'),(lathe([(.0145,.150),(.0145,.160),(.010,.166),(.0001,.167)],40,(0,0,.006)),STL,'cartilage'),(lathe([(.007,-.044),(.007,-.060),(.0095,-.062),(.0095,-.068),(.006,-.070),(.0055,-.086)],30,(0,0,.004)),STL,'cartilage')]
    return L
def hnd(C,wr,u,d,sc=.092,mir=1,sl=WHT,sk=S2,off=.12,a0=-.30):
    m,I=hand(*C);h,f=place(m,I,wr,u,d,sc,mir);h.fix_normals();s=sleeve(m,I,0,off=off,a0=a0);q=trimesh.Trimesh(f(s.vertices),s.faces,process=False);q.fix_normals();return [(h,sk,'skin'),(q,sl,'skin')]
TW_=({2:(38,40,22),3:(42,42,24),4:(46,44,26),5:(48,44,24),1:(18,22,30)},{2:4,3:1,4:-3,5:-7,1:-22})
RC_=({2:(16,20,12),3:(18,22,12),4:(22,24,14),5:(28,26,14),1:(4,14,18)},{2:6,3:1,4:-4,5:-9,1:-16})
GR_=({2:(44,46,24),3:(48,48,26),4:(52,50,26),5:(54,50,26),1:(20,18,22)},{2:3,3:0,4:-2,5:-5,1:-30})
def show_(L,f,bg=(176,160,214)):show(L,ME+'t/'+f,bg=bg,k=2)
if __name__=='__main__':
    w=[a for a in sys.argv[1:] if a!='t'] or ['valve','hand','mon','gas','tea'];sv=lambda n,o:pickle.dump(o,open(A_+n+'.pkl','wb'));st=lambda d:{k:v for k,v in d.items() if k!='pix'}
    if 'valve' in w:
        o=[];VK=dict(w=150,h=280,ext=.270,cen=(0,.040,0),yaw=-6,pitch=2)
        for a in((-120,120) if T else np.linspace(-120,120,17)):d=rend(valve(a),**VK);q=st(d);q['k']=d['pix']((0,0,.03));q['b0']=d['pix']((0,.066,.006));q['b1']=d['pix']((0,.142,.006));q['out']=d['pix']((0,-.086,.004));o.append(q);print('v',round(time.time()-t0,1),flush=True)
        sv('valve',o);show_([o[0],o[-1]],'valve.png')
    if 'hand' in w:
        S=520/.545*1.0;K=lambda w,h:dict(w=w,h=h,ext=h/ (280/.270),edge=.012);o={}
        # turning hand: comes from the lower right, back of hand to us, fingertips round the knob
        o['turn']=[st(rend(hnd(TW_,(.040+.006*math.sin(r),-.082,.052),(-.42+.26*r,.88,-.16),(.34,.30,.88),mir=1),**K(210,300),cen=(.040,-.055,0))) for r in((0,) if T else (-1,-.5,0,.5,1))]
        o['pull']=st(rend(hnd(RC_,(.085,-.075,.05),(-.86,.48,.05),(.25,.42,.86),mir=1),**K(260,240),cen=(.045,-.055,0)));print('h',round(time.time()-t0,1),flush=True);sv('hand',o);show_([o['turn'][0],o['turn'][-1],o['pull']],'hand.png')
    if 'mon' in w:
        L=[(rbox(-.135,.135,-.095,.095,-.03,.030,.022),CRM,'cartilage'),(rbox(-.118,.118,-.062,.080,.026,.0345,.008),DRK,'x'),(rbox(-.02,.02,-.14,-.09,-.02,.01,.006),STL,'cartilage')]+[(lathe([(.0001,.036),(.0075,.036),(.0085,.033),(.0085,.028)],28,(x,-.079,0),ax='z'),p,'cartilage') for x,p in((-.09,RDK),(-.062,BLU_),(-.034,GRN_))]+[(lathe([(.0001,.044),(.011,.044),(.0125,.040),(.0125,.028)],32,(.088,-.079,0),ax='z'),STL,'cartilage')]
        d=rend(L,300,250,.262,cen=(0,-.018,0),yaw=0,pitch=0);q=st(d);q['scr']=[d['pix']((-.114,.076,.03)),d['pix']((.114,-.058,.03))];e=rend(L,136,114,.262,cen=(0,-.018,0));r=st(e);r['scr']=[e['pix']((-.114,.076,.03)),e['pix']((.114,-.058,.03))];q['small']=r;sv('mon',q);show_([q],'mon.png')
    if 'gas' in w:
        L=[(rbox(-.112,.112,-.10,.10,-.05,.03,.016),STL,'cartilage'),(rbox(-.098,.098,-.002,.082,.026,.033,.006),DRK,'x'),(rbox(-.026,.026,-.064,-.030,.022,.046,.008),BLU_,'cartilage'),(rbox(-.124,.124,-.118,-.098,-.05,.045,.006),CRM,'cartilage')]
        d=rend(L,280,270,.262,cen=(0,-.005,0),yaw=0,pitch=3);q=st(d);q['scr']=[d['pix']((-.096,.080,.03)),d['pix']((.096,.0,.03))];q['port']=d['pix']((0,-.050,.046))
        B=lathe([(.0001,-.036),(.0095,-.036),(.0105,-.033),(.0105,.040)],36);S=[(B,GLS,'cartilage'),(lathe([(.0001,-.033),(.0085,-.033),(.0085,.018),(.0001,.018)],36),RDK,'cartilage'),(lathe([(.0001,-.052),(.0035,-.052),(.004,-.036)],24),WHT,'cartilage'),(lathe([(.0105,.040),(.018,.040),(.018,.044),(.0001,.044)],36),WHT,'cartilage'),(lathe([(.0045,.044),(.0045,.066),(.012,.066),(.012,.071),(.0001,.071)],36),WHT,'cartilage')]
        e=rend(S,70,190,.150,cen=(0,.010,0));a=rend(S[1:],70,190,.150,cen=(0,.010,0));k=a['pid']==0;e['im'][k]=np.clip(a['im'][k]*.85+e['im'][k]*.15,0,255);q['syr']=st(e);sv('gas',q);show_([q,q['syr']],'gas.png')
    if 'tea' in w:
        gl=lathe([(.0001,.0),(.016,.0),(.019,.004),(.0165,.030),(.0195,.056),(.0215,.066)],48);te=lathe([(.0001,.004),(.0155,.004),(.0152,.030),(.0178,.054),(.0001,.054)],48);sc=lathe([(.0001,-.004),(.022,-.004),(.034,.002),(.034,.0035),(.02,.0),(.0001,.0)],48)
        R=nview(0,0,0);T_f=lambda m:m;H_=hnd(GR_,(.058,-.066,.036),(-.62,.76,.06),(.42,.22,.88),sc=.088,mir=1,sl=GW,sk=S1)
        gl.apply_scale(1.45);te.apply_scale(1.45);K=dict(w=230,h=300,ext=300/(520/.46),cen=(.030,-.025,0),yaw=0,pitch=8);b=rend([(te,TEAG,'cartilage')]+H_,**K);g=rend([(gl,GLS,'cartilage')]+H_,**K);im=b['im'].copy();k=g['pid']==0;t_=b['pid']==0;im[k&t_]=np.clip(b['im']*.72+g['im']*.34,0,255).astype(np.uint8)[k&t_];im[k&~t_]=g['im'][k&~t_];o=dict(im=im,m=b['m']|g['m'],top=b['pix']((0,.095,0)),clear=k&~t_);sv('tea',o);show_([o],'tea.png')
