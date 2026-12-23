import os,sys;sys.dont_write_bytecode=True
os.chdir('/home/claude/px/mesh')
sys.path[:0]=['/home/claude/px/vid/jumpremote']
import geo;from geo import *
import pickle
ME='/home/claude/px/vid/firstdomino/'
Q['ivory']=hx('10241c 1a3a2c 26543e 347054 468c6a 60a684 80bea0 a6d4bc ccE8d8 e8f6ee ffffff');Q['terra']=hx('3a2414 5c3c20 805830 a27644 c09460 d6b080 e6c89e f2dcbc faecd8 fffaf0 ffffff')
CAM=camera(-34,6,300,(0,.42,0))
P0=dict(shL=(-34,0,2),shR=(-34,0,-2),elL=(-66,-24,0),elR=(-66,24,0),neck=(20,0,0),waist=(2,0,0))
def f(P,cam=CAM,h=520,w=300,**k):d=render(mother(P),cam,w=w,h=h,aon=14,aol=.12,edge=.012);faceit(d,who='fskin',**k);return d
o={'read':[]}
g=lambda P:poser(dict(dict(sc=.95,sx=.86),**P))
for a in(0,1.2):
    P=dict(P0,neck=(20+a,0,0),waist=(2+a,0,0));d=f(P,open_=.2);o['read'].append(dict(im=d['im'],m=d['m'],w=[tuple(proj(CAM,g(P)(np.array([[s*.40,.045,-.0]]),'h_skinc')[0])[:2]) for s in(1,-1)]));print(o['read'][-1]['w'])
d=f(dict(P0,neck=(-4,0,0)),open_=1);o['up']=dict(im=d['im'],m=d['m'],w=o['read'][0]['w'])
# family
CF=camera(-18,6,190,(0,-.1,0))
Q['ivory']=hx('1e1428 322240 4a3460 654a82 8264a2 9e82bc b8a0d0 d0bce2 e4d6f0 f4ecfa ffffff');Q['terra']=hx('0c1424 14223a 1e3454 2a4a70 3a628c 527ea6 749abc 9cb8d0 c2d4e2 e2ecf2 ffffff')
SM=dict(shL=(-22,0,4),shR=(-22,0,-4),elL=(-58,-30,0),elR=(-58,30,0),neck=(14,0,0))
d=f(dict(SM,rroot=(0,14,0)),cam=CF,open_=1,h=420,w=220);o['mum']=dict(im=d['im'],m=d['m'])
Q['shirt']=hx('1a1210 2e221c 46362c 604c3e 7c6452 987e68 b29a82 cab49c dfceb8 f0e6d8 ffffff')
S=dict(rroot=(0,8,0),hipL=(-84,0,-7),hipR=(-84,0,7),knL=(80,0,0),knR=(76,0,0),waist=(20,0,0),neck=(16,0,0),shL=(-26,0,4),shR=(-26,0,-4),elL=(-56,-26,0),elR=(-56,26,0),root=(0,-.38,0))
ch=[(cat(rbox(-.24,.24,-.53,-.48,-.24,.24,.02,3),rbox(-.24,.24,-.42,.06,-.27,-.22,.02,3)),None,Q['coral'],'gloss','chair'),(cat(*[cyl((a,-.5,b),(a*1.1,FL,b*1.1),.014) for a in(-.2,.2) for b in(-.2,.2)]),None,Q['steel'],'gloss','legs')]
d=render(man(S,'shirt','jean')+ch,CF,w=220,h=420,aon=14,aol=.15,edge=.014);faceit(d);o['man']=dict(im=d['im'],m=d['m'])
pickle.dump(o,open(ME+'a/her.pkl','wb'));show([(x['im'],x['m']) for x in(o['read'][0],o['up'],o['mum'],o['man'])],ME+'t/her.png',k=2)
