"""the winner, half figure: palm up in front of her, the coin will float over it; and a patient holding a tablet"""
from bk_folk import *
PB_=[((-1.0,1.6,2.0),2.4,.30),((.8,1.2,-.9),1.1,.25)]
def bust(i,b,cam,f,keepc=None):
    L,P=who(i,b,False);wn='fskin' if LK_[i][0]=='w' else 'skin';d=render(L,cam,w=300,h=520,aon=14,aol=.25,edge=.02,pls=PB_);paint(d,**dict(dict(o=1.,mouth=0.,brow=.4,bd=False),**f),who=wn);return dict(im=mlit(d,'am'),m=d['m']),P
CW=camera(-8,4,610,(-.045,.555,0))
def win():
    b=dict(ST,sc=.95,sx=.80,waist=(2,0,0),neck=(3,0,0),twL=0.,twR=0.,rroot=(0,0,0));b=hold2(b,np.array([-.10,.30,.36]),'R',(.35,.05,.95),(0,1,0));o={}
    for k,(f,n) in dict(calm=(dict(brow=.5,gaze=-.001,gy=-.002),(5,4,0)),blink=(dict(o=.05,brow=.5),(5,4,0)),wow=(dict(o=1.25,brow=1.6,mouth=.55,gy=-.002),(1,2,0)),down=(dict(o=.6,brow=.4,gy=-.004),(14,6,0)),flat=(dict(o=.8,brow=-.1),(4,0,3))).items():
        o[k],P=bust(0,dict(b,neck=n),CW,f);print(k,time.time()-t0,flush=True)
        if 'q' in sys.argv and k=='calm':break
    c=hpt(P,'R');o['palm']=tuple(float(a) for a in proj(CW,c[None])[0,:2]);dump('win' if 'q' not in sys.argv else 'winq',o);return o
def pat():
    CP=camera(8,4,400,(.0,.50,0));b=dict(ST,sc=1.0,waist=(2,0,0),neck=(3,0,0),twL=0.,twR=0.,rroot=(0,0,0),sx=1.);b=hold2(b,np.array([.09,.26,.36]),'L',(-.35,.05,.95),(0,1,0));o={}
    for k,(f,n) in dict(calm=(dict(brow=.6,gy=-.001),(3,0,0)),blink=(dict(o=.05,brow=.6),(3,0,0)),down=(dict(o=.65,brow=.9,gy=-.004,gaze=.002),(13,-6,0)),q=(dict(o=1.,brow=1.2,gaze=-.003,gy=.003),(-2,6,-6))).items():
        o[k],P=bust(3,dict(b,neck=n),CP,f);print(k,time.time()-t0,flush=True)
        if 'q' in sys.argv:break
    c=hpt(P,'L');o['palm']=tuple(float(a) for a in proj(CP,c[None])[0,:2]);dump('pat' if 'q' not in sys.argv else 'patq',o);return o
if __name__=='__main__':
    I=[]
    for n,g in(('win',win),('pat',pat)):
        if n in sys.argv:
            o=g()
            for k,q in o.items():
                if k!='palm':a=q['im'].copy();a[~q['m']]=(190,130,70);cv2.circle(a,tuple(int(z) for z in o['palm']),4,(255,0,0),1);I.append(a)
    cv2.imwrite(HERE+'t/bust_%s.png'%sys.argv[1],np.concatenate(I,1)[...,::-1])
