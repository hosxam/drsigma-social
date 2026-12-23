from bake1 import *
CFC=lambda k,ppm,off=(0,0),y=-6,p=5:camera(y,p,ppm,tuple(tow(R[k][0],np.array([[0,6.75,.6]]))[0]+np.array([off[0],off[1],0])))
CF=CFC('F',900,(0,-.055));CG=CFC('G',900,(-.01,-.055));CU=CFC('U',760,(.02,-.06));CT=CFC('G',640,(-.03,-.02))
def soft(a):
    l=cv2.resize(cv2.resize(a,(60,104),interpolation=cv2.INTER_AREA),(300,520),interpolation=1).astype(float);return (np.floor(l/18+(np.tile(B8,(66,38))[:520,:300,None]+.5)*.95)*18).clip(0,255).astype(np.uint8)
def close():
    U_=dict(R['U'][0]);[U_.__setitem__(k,R['F'][0][k]) for k in('shL','elL','twL')];R['U']=(U_,R['U'][1])
    o={}
    def one(k,b,f,cam,mx=None,n=(0,0,0),**kw):g,m=st(k,b,mx,n=n);return pk(sh(mom(m)+boy(g,b,**f),cam,f,**kw))
    for n,c in(('F',CF),('G',CG),('U',CU),('T',CT)):d=render(room(),c,aon=8,edge=.03);a=d['im'];a[~d['m']]=(60,80,140);o['bg'+n]=soft(a)
    o['F']=[one('F',b,dict(FF,jaw=.18+.26*b),CF,n=(-5*b,0,0)) for b in np.linspace(0,1,6)]
    o['T']=[one('G',.35,dict(jaw=.12,lid=l,pale=.22,red=0,gaze=(0,-.1)),CT,n=(n_,0,0)) for l,n_ in((.10,-6),(.35,-4),(.6,-2),(.8,-1),(1.,0),(1.,1))]
    o['G']=[one('G',b,GG,CG) for b in(.30,.40,.50)]
    o['U']=[one('U',b,dict(jaw=j,lid=l,sm=.9,red=.4,gaze=g),CU,n=(n_,0,0),wor=.0,op=.9) for b,j,l,n_,g in((.3,0,-.1,0,(0,.05)),(.4,.22,-.1,-2,(0,.05)),(.5,.36,-.1,-1,(0,.05)),(.4,.12,-.1,1,(0,.05)),(.35,.0,1.,0,(0,0)))]
    dump('close',o)
NP=dict(rroot=(0,8,0),root=(0,0,0),waist=(2,0,0),neck=(0,0,0),shL=(0,0,-10),shR=(0,0,10),elL=(-12,0,0),elR=(-12,0,0))
NC=camera(0,2,900,(.0,.655,.0))
def nurses():
    o=[]
    for a,op,w in((78,.8,0.),(70,.8,0.),(44,.85,.1),(16,.95,.35),(-6,1.05,.7),(-3,1.1,1.),(0,1.1,1.),(1,.1,1.)):
        d=render(nurse(dict(NP,neck=(2,a,0))),NC,aon=16,aol=.2,edge=.008,line=(14,8,26));o.append(pk(mface(d,op,w,(-.10,-.10) if a<20 else (0,0))))
    dump('nurse',o)
if __name__=='__main__':
    for k in(sys.argv[1:] or('close','nurses')):globals()[k]()
    def cp(bg,q):im=bg.copy();x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return im
    c=load_('close');n=load_('nurse');g=np.full((520,300,3),(200,150,60),np.uint8)
    o=[cp(c['bgF'],c['F'][0]),cp(c['bgF'],c['F'][5]),cp(c['bgT'],c['T'][1]),cp(c['bgT'],c['T'][4]),cp(c['bgG'],c['G'][1]),cp(c['bgU'],c['U'][0]),cp(c['bgU'],c['U'][2])]+[cp(g,n[i]) for i in(0,2,3,4,5,6,7)]
    cv2.imwrite(AA+'../ref/b2.png',np.concatenate([np.concatenate(o[:7],1),np.concatenate(o[7:],1)])[...,::-1])
