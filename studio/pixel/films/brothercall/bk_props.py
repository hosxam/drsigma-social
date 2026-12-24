from bset import *
A=[a for a in sys.argv[1:] if a!='test']
PLC=[((.32,.42,-.30),.55,.25),((-1.0,1.2,.6),1.8,.25),((0,1.4,.4),1.9,.3)]
LK2=dict(g=(.80,.7,.55),amb=(.30,.36,.46))
def desk_():m=rbox(-1.2,1.2,-.045,0,-1.,1.,.012,3);return [(m,np.asarray(m.vertices)*np.array([1.,1,.10]),G_['desk'],'wood','desk')]
def key(kind):
    """axis along +y, tip at the origin"""
    o=[cyl((0,0,0),(0,.052,0),.0034,14),mv(rbox(-.011,-.001,.004,.010,-.0018,.0018,.0008,1)),mv(rbox(-.013,-.001,.014,.019,-.0018,.0018,.0008,1)),mv(lathe([(.0034,-.002),(.0062,-.002),(.0062,.002),(.0034,.002)],16),t=(0,.050,0))]
    if kind=='fam':   # a little family tree: one above, two below, joined
        R_=lambda c,r:mv(lathe([(.001,-.0028),(r,-.0028),(r,.0028),(.001,.0028)],26),rot(90,0,0),c);T_=lambda c,r:tube(np.stack([c[0]+r*np.cos(np.linspace(0,2*np.pi,28)),c[1]+r*np.sin(np.linspace(0,2*np.pi,28)),0*np.linspace(0,1,28)],1),.0022,8)
        o+=[cyl((0,.05,0),(0,.066,0),.003,10),cyl((-.019,.066,0),(.019,.066,0),.003,10),cyl((-.019,.066,0),(-.019,.074,0),.003,10),cyl((.019,.066,0),(.019,.074,0),.003,10),cyl((0,.066,0),(0,.094,0),.003,10)]
        for c in((-.019,.083,0),(.019,.083,0),(0,.104,0)):o+=[R_(c,.0095),T_(c,.0098)]
    else:
        a=np.linspace(0,2*np.pi,40);o+=[tube(np.stack([.019*np.cos(a),.072+.019*np.sin(a),0*a],1),.0042,10)]
    return cat(*o)
def open_lock(P):
    """same folder with the shackle sprung"""
    o=[]
    for q in P:
        if q[4]=='shk':
            c=np.array([.214,.0,.061]);m=mv(q[0],np.eye(3),-c);R=rot(0,38,0);q=(mv(m,R,c+np.array([.010,.004,.008])),)+q[1:]
        o.append(q)
    return o
if 'file' in A:
    C=camera(8,58,800,(.135,.03,.0));o={}
    P=desk_()+folder(0);s=shot(P,C,pls=PLC,**LK2);o['shut']=slim(s);p2=desk_()+open_lock(folder(0));o['unl']=slim(shot(p2,C,pls=PLC,**LK2));o['open']=[slim(shot(desk_()+folder(a,lock=False),C,pls=PLC,**LK2)) for a in((28,) if T else (10,28,50,74))]
    q=np.array([(.055,.0405,-.098),(.185,.0405,-.098),(.185,.0405,-.052),(.055,.0405,-.052)]);o['plate']=proj(C,q)[:,:2];o['pl']=proj(C,np.array([(.045,.04,-.105),(.195,.04,-.105),(.195,.04,-.045),(.045,.04,-.045)]))[:,:2]
    q=np.array([(.012,.032,-.150),(.228,.032,-.150),(.228,.032,.148),(.012,.032,.148)]);o['page']=proj(C,q)[:,:2];o['lock']=proj(C,np.array([(.208,.06,.046)]))[0,:2];save('file',o);pic('file',[o['shut']['im'],o['unl']['im'],o['open'][0]['im']],1.5)
if 'lock' in A:
    C=camera(14,46,2000,(.207,.072,.036));o={};o['shut']=slim(shot(desk_()+folder(0),C,pls=PLC,**LK2));o['unl']=slim(shot(desk_()+open_lock(folder(0)),C,pls=PLC,**LK2));o['hole']=proj(C,np.array([(.208,.0645,.046)]))[0,:2]
    for k,pal in(('fam','grey'),('her','rose')):
        for i,rz in enumerate((-14,)):
            m=mv(key(k),rot(8,20,rz),(.208,.0645,.046));d=shot([(m,None,G_[pal],'gloss','k')],C,pls=PLC,**LK2);d['im'][~d['m']]=0;o[k]=slim(d)
    save('lock',o);z=o['shut']['im'].copy();z[o['fam']['m']]=o['fam']['im'][o['fam']['m']];y=o['unl']['im'].copy();y[o['her']['m']]=o['her']['im'][o['her']['m']];pic('lock',[z,y],1.5)
if 'hs' in A:
    o={}
    for n,(ya,pi,ro,pp,w,h) in dict(big=(0,0,0,1150,300,300),ear=(-20,6,0,1050,300,300)).items():
        C=camera(ya,pi,pp,(0,0,0));m=mv(hset(),rot(0,0,0) if n=='big' else np.stack([np.array([-.16,.95,-.25]),np.array([-.95,-.2,-.2]),np.array([-.24,.2,.95])],1));d=shot([(m,None,G_['crim'],'gloss','h')],C,w=w,h=h,pls=[((-1.,.9,1.2),1.6,.3),((1.2,.3,.6),1.,.2),((0,1.,1.),1.4,.3)]);o[n]=slim(d)
    # ear cup looked at from in front: the holes we fly into
    m=[(mv(hset(),rot(0,0,0)@rot(-90,0,0)),None,G_['crim'],'gloss','h')];hl=[]
    for r,n in((0,1),(.011,6),(.021,12)):
        for i in range(n):a=2*np.pi*i/n;hl.append(cyl((-.098+r*np.cos(a),r*np.sin(a),.030),(-.098+r*np.cos(a),r*np.sin(a),.040),.0030,10))
    C=camera(0,0,3000,(-.098,.012,0));d=shot(m+[(cat(*hl),None,G_['dark'][:3].repeat(4,0)[:11],'x','holes')],C,pls=[((-.6,.7,.9),1.3,.3),((.6,.1,.6),.7,.2),((0,1.,1.),1.4,.3)]);o['cup']=slim(d);o['cupc']=proj(C,np.array([(-.098,0,.036)]))[0,:2]
    save('hs',o);z=[np.pad(o[k]['im'],((0,520-o[k]['im'].shape[0]),(0,0),(0,0))) for k in('big','ear','cup')];pic('hs',z,1.3)
if 'pad' in A:
    C=camera(-10,60,900,(.0,.02,.0));w_=lambda *a:rbox(*a,.003,3)
    P=desk_()+[(w_(-.105,.105,0,.018,-.15,.15),None,G_['cream'],'x','pad'),(rbox(-.108,.108,.0,.024,-.165,-.140,.004,3),None,G_['crim'],'gloss','bind')];s=shot(P,C,pls=PLC,**LK2);o=dict(bg=slim(s),q=proj(C,np.array([(-.100,.019,-.138),(.100,.019,-.138),(.100,.019,.146),(-.100,.019,.146)]))[:,:2])
    # open law book
    def pg(sx):return grid(lambda u,v:(sx*(.004+.20*u),.030+.022*math.sin(math.pi*min(1,u*1.05))**.7-.012*u,(.15-.30*v) if sx>0 else (-.15+.30*v)),40,20)
    def pg(sx):
        g=grid(lambda u,v:(sx*(.004+.20*u),.030+.022*math.sin(math.pi*min(1,u*1.02))**.7-.010*u,-.15+.30*v),40,20)
        return trimesh.Trimesh(g.vertices,g.faces if sx<0 else g.faces[:,::-1],process=False)
    B=desk_()+[(cat(rbox(-.218,-.004,0,.010,-.162,.162,.004,3),rbox(.004,.218,0,.010,-.162,.162,.004,3)),None,G_['wall'],'x','bcov'),(cat(rbox(-.205,-.003,.010,.024,-.152,.152,.003,3),rbox(.003,.205,.010,.024,-.152,.152,.003,3)),None,G_['cream'],'x','blk'),(cat(pg(-1),pg(1)),None,G_['cream'],'x','page'),(BX(-.006,.006,.030,.033,-.15,.19),None,G_['crim'],'x','rib')]
    C=camera(-6,56,560,(.0,.03,.0));s=shot(B,C,pls=PLC,**LK2);o['book']=slim(s);qz=lambda sx,u:.030+.022*math.sin(math.pi*min(1,u*1.02))**.7-.010*u
    o['qr']=proj(C,np.array([(.004+.2*a,qz(1,a),z) for a,z in((.10,-.145),(.93,-.145),(.93,.145),(.10,.145))]))[:,:2];o['ql']=proj(C,np.array([(-(.004+.2*a),qz(1,a),z) for a,z in((.93,-.145),(.10,-.145),(.10,.145),(.93,.145))]))[:,:2]
    save('pad',o);pic('pad',[o['bg']['im'],o['book']['im']],1.5)
