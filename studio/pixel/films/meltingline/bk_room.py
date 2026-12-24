from dset import *
base_=room()+monitor()+chair(CX,CZ,CRY)
def one(q,arm,m,o,nk=(0,18,0),b=.2):return shot(base_+him_(seated(q,arm,nk)),CW,(('skin',dict(mouth=m,o=o,brow=b)),))
o={}
o['man']=[slim(one(*a)) for a in ([(1,1,1.,.2)] if T else [(.1,0,0.,1.),(.1,3,.6,1.),(.25,3,.3,1.,(0,18,4)),(.9,1,1.,.2),(1.,2,1.,.2),(.6,0,.8,.2)])];print('man',time.time()-t0,flush=True)
x,y,z,w,h=MON;o['scr']=proj(CW,np.array([(x-w/2,y+h/2,z),(x+w/2,y+h/2,z),(x+w/2,y-h/2,z),(x-w/2,y-h/2,z)]))[:,:2]
L=[(nurseP(0),None,0.,.1,0.,1.),(nurseP(1),None,0.,.8,.4,1.),(nurseP(2),.12,1.4,.7,.4,1.)]+[(runP(i),i/8,1.7,.5,.3,1.) for i in range(8)];o['nur']=[]
for P,ph,am,b,m,e in (L[:3]+L[5:6] if T else L):q=shot(nur_(P,ph,am),CW,(('fskinN',dict(brow=b,mouth=m,o=e)),));q['im'][~q['m']]=0;o['nur'].append(slim(q))
print('nurse',time.time()-t0,flush=True)
save('room',o)
# long wall and a close run
CR_=camera(0,5,205,(0,.05,0))
def rshot(P,ph,am,b,m):q=shot(nur_(P,ph,am),CR_,(('fskinN',dict(brow=b,mouth=m)),),w=340);q['im'][~q['m']]=0;return slim(q)
o={'bg':slim(shot(room(),camera(0,5,205,(0.,.05,0)),w=900,aon=6))};o['run']=[rshot(runP(i,x=0,z=.25,ry=66,look=-24),i/8,1.8,.5,.35) for i in ((1,) if T else range(8))]
P=hands_(base('N',root=(0,0,.25),rroot=(0,100,0),neck=(14,0,0),waist=(12,0,0)),R=((-.10,.10,.46),(.1,-.4,1.),(0,-1,0)),L=((.10,.10,.40),(-.1,-.4,1.),(0,-1,0)));o['stand']=rshot(P,None,0.,.2,0.)
save('run',o);z=o['bg']['im'][:,280:620].copy();r=o['run'][0];z[r['m']]=r['im'][r['m']]
R=pickle.load(open(A_+'room'+('_t' if T else '')+'.pkl','rb'))
def cmp_(i,j):a=R['man'][i]['im'].copy();n=R['nur'][j];a[n['m']]=n['im'][n['m']];return a
pic('bk',([cmp_(0,0),cmp_(0,2)] if T else [cmp_(1,0),cmp_(3,1),cmp_(4,2),cmp_(5,6)])+[z],1)
