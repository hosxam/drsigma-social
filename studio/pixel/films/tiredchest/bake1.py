from room import *
R=load_('rig') if os.path.exists(AA+'rig.pkl') else rig()
def sk(cam):
    return None
def rooms():
    o={}
    for n,c in(('W',WC_),('M',MC)):
        d=render(room(),c,aon=20,aol=.35,edge=.03,line=(18,6,18));o[n]=dict(im=d['im'],win=~d['m'],clock=tuple(proj(c,np.array([[CL[0],CL[1],ZB+.055]]))[0][:2]),rad=.2*c['ppm'],toy=tuple(proj(c,TOY[None]+[0,.1,0])[0][:2]),sill=proj(c,np.array([[WI[0],WI[2],ZB],[WI[1],WI[3],ZB]]))[:,:2])
    dump('rooms',o)
def st(k,b=0.,mix_=None,**dn):
    g,m=R[k];g=dict(g);m=dict(m)
    if mix_:h,q=R[mix_[0]];g=mix({**KP,**g},{**KP,**h},mix_[1]);m=mix({**m,'sc':.95,'sx':.86},{**q,'sc':.95,'sx':.86},mix_[1]);
    for a in('sc','sx'):
        for z in(g,m):
            if a in z:z[a]=float(np.asarray(z[a]).ravel()[0])
    if 'n' in dn:g['neck']=np.array(g['neck'],float)+np.array(dn['n'])
    return g,m
FF=dict(jaw=.35,cry=.14,lid=-.1,red=.35,gaze=(.05,0));GG=dict(jaw=.10,lid=1.,red=0.,pale=.22)
def lap(cam):
    o={}
    def one(k,b,f,mx=None,n=(0,0,0),**kw):g,m=st(k,b,mx,n=n);return pk(sh(mom(m)+boy(g,b,**f),cam,f,**kw))
    o['F']=[one('F',b,dict(FF,jaw=.16+.24*b),n=(-5*b,0,0)) for b in np.linspace(0,1,6)]
    o['T']=[one('F',.35*(1-k),dict(FF,jaw=.3-.2*k,cry=.14*(1-k),lid=l,pale=.22*k,red=.35*(1-k)),('G',k)) for k,l in((.15,.15),(.35,.35),(.55,.55),(.75,.75),(.92,1.))]
    o['G']=[one('G',b,GG,wor=.6,op=.8) for b in(.30,.40,.50)]
    o['U']=[one('U',b,dict(jaw=j,lid=l,sm=.9,red=.4,gaze=(.2,0)),n=(n_,0,0),wor=.0,mg=(.2,-.2)) for b,j,l,n_ in((.3,0,-.1,0),(.4,.22,-.1,-2),(.5,.34,-.1,-1),(.4,.12,-.1,1),(.35,0,1.,0))]
    return o
def laps():dump('lapM',lap(MC));dump('lapW',lap(WC_))
if __name__=='__main__':
    for k in(sys.argv[1:] or('rooms','laps')):globals()[k]()
    r=load_('rooms')
    def cp(bg,q):im=bg.copy();x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return im
    o=[]
    for n in'WM':
        try:l=load_('lap'+n)
        except Exception:l=None
        o+=[cp(r[n]['im'],l['F'][0]),cp(r[n]['im'],l['F'][5]),cp(r[n]['im'],l['T'][2]),cp(r[n]['im'],l['G'][1]),cp(r[n]['im'],l['U'][1])] if l else [r[n]['im']]
    cv2.imwrite(AA+'../ref/b1.png',np.concatenate(o,1)[...,::-1] if len(o)<6 else np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)])[...,::-1])
