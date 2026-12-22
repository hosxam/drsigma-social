from geo import *
import pickle,time,sys
T0=time.time();OUT=D_+'cache/';os.makedirs(OUT,exist_ok=True)
def save_(n,o):pickle.dump(o,open(OUT+n+'.pkl','wb'),4);print(n,round(time.time()-T0),flush=True)
def lungpal(k):return (P_['lung']*(1-.62*k)+P_['lungsick']*.62*k).astype(np.uint8)
BK=[('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')];FR=[('cage','ribfront|stern|clav','bone','bone'),('cage','cartfront','cart','cartilage')]
AIRL=[('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','thyroid|cricoid','cart','cartilage')]
A8=6
def cam(tag,C,nk,ns,nb,nh):
    c=dict(C,aon=A8);B3=[0,.5,1.][:nb] if nb==3 else [0,1.]
    if want(tag+'cage'):save_(tag+'cage',dict(back=[crop(pk(sprite(BK,deform=lambda v,n:cagebr(v,b),**c))) for b in B3],front=[crop(pk(sprite(FR,deform=lambda v,n:cagebr(v,b),**c))) for b in B3]))
    if want(tag+'rl'):save_(tag+'rl',[[crop(pk(sprite([('lung','(?i)right.*segment',lungpal(k),'lung')],deform=lambda v,n:rlung(v,k,b*(1-.8*k)),**c))) for b in B3] for k in np.linspace(0,1,nk)])
    if want(tag+'ll'):save_(tag+'ll',[[crop(pk(sprite([('lung','(?i)left.*segment|lingul.*segment','lung','lung')],deform=lambda v,n:llung(v,s,b),**c))) for b in B3] for s in np.linspace(0,1,ns)])
    if want(tag+'misc'):
        o={'di':[],'air':[],'ijv':[]}
        for s in np.linspace(0,1,ns):
            q=[]
            for b in B3:
                organ._C['dia']=diaph(s,b);q.append(crop(pk(sprite([('dia','.',MUS,'tube'),('liver','lobe|seg','liver','lobe')],deform=lambda v,n:v-np.array([0,.030*s+.008*b,0]) if n!='dia' else v,**c))))
            o['di'].append(q);o['air'].append(crop(pk(sprite(AIRL,deform=lambda v,n:shift(v,s,'air'),**c))));organ._C['ijv']=ijv(s);o['ijv'].append(crop(pk(sprite([('ijv','.','vein','wet')],**c))))
        save_(tag+'misc',o)
    if want(tag+'heart'):save_(tag+'heart',[[crop(heartim(i/nh,q,C,aon=5)) for i in range(nh)] for q in np.linspace(0,1,ns)])
want=lambda n:not sys.argv[1:] or any(n==a for a in sys.argv[1:])
if __name__=='__main__':
    if want('Cglass'):d=sprite([('skinm','.','skin','skin')],**dict(CC,aon=2));save_('Cglass',crop(pk(d)))
    if want('Pman'):
        o=[]
        for b in(0,.5,1.):
            d=sprite(MAN,deform=lambda v,n:skinbr(v,b),**dict(CP,aon=12));o.append(dict(calm=crop(pk(face(d,.9))),bad=crop(pk(face(d,1.05,0,.8,.35+.65*b))),shut=crop(pk(face(d,.05,0,.3)))))
        save_('Pman',o)
    cam('C',CC,9,5,3,8);cam('P',CP,7,4,3,6)
    if want('G'):
        G=dict(w=270,h=420,ext=.2367,cen=(.008,.4877,.03),yaw=-8,pitch=4)
        save_('G',[[crop(heartim(i/8,q,G,s=0,pin=p,aon=8)) for i in range(8)] for q,p in((0,0),(.0,.35),(.15,.7),(.4,1.),(.7,1.),(1.,1.))])
    if want('L'):
        c=dict(w=300,h=520,ext=.46,cen=(-.052,.49,-.041),yaw=52,pitch=0,aon=12);up=lambda v:v+np.array([0,.022,0])*(sm(v[:,1],.30,.42)*(1-sm(v[:,1],.50,.60)))[:,None]
        a=sprite(MAN[:1],deform=lambda v,n:up(arm(v,120)),**c);o=dict(skin=pk(a));o['cage']=pk(sprite(BK+FR,**c));o['P']=a['P'];o['view']=a['view']
        o['lung1']=pk(sprite([('lung','(?i)segment',lungpal(1.),'lung')],deform=lambda v,n:rlung(v,1.) if v[:,0].mean()<0 else v,**c));o['lung0']=pk(sprite([('lung','(?i)segment','lung','lung')],**c));save_('L',o)
    if want('N'):
        nr=np.asarray(organ._load('skinm')[0][1].vertex_normals);o=[]
        for q in np.linspace(0,1,7):
            d=sprite(MAN,deform=lambda v,n:jugout(v,q,nr) if isk(v) else v,**dict(w=300,h=520,ext=.40,cen=(0,.70,0),yaw=22,pitch=0,aon=10));e=face(d,.75,0,.8,.8);im=e['im'].astype(float);D=jdist(d['P'].reshape(-1,3)).reshape(520,300);k=(np.exp(-(D/.0056)**2)*q*d['m'])[...,None];im=im*(1-k*np.array([.62,.46,.06]))+np.array([10,16,34])*k;e['im']=np.clip(im,0,255).astype(np.uint8);o.append(crop(pk(e)))
        save_('N',o)
    print('DONE',time.time()-T0)
