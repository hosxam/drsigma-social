from boy import *
A=lambda ul,ll,ft,up:dict(ul=ul,ll=ll,ft=ft,up=up)
def mk(L,R,arm,fore,sp,hd,curl=20):
    """L,R legs as A(); arm dir (x out,y,z), fore dir; spine lean deg forward"""
    P={}
    for s,x,q in(('L',1,L),('R',-1,R)):
        m=np.array([x,1,1]);P['ul'+s]=np.array(q['ul'],float)*m;P['ll'+s]=np.array(q['ll'],float)*m;P['ft'+s]=(np.array(q['ft'],float)*m,np.array(q['up'],float)*m);P['ua'+s]=np.array(arm,float)*m;P['la'+s]=np.array(fore,float)*m;f=nrm(np.array(fore,float)*m);P['ha'+s]=(f,np.array([x*.9,.3,-.1]));P['curl'+s]=curl
    P['spine']=(sp,0,0);P['head']=hd;return P
fl=((.12,0,1),(0,1,0))
K=[mk(A((.10,-.75,.66),(.05,-.80,-.60),*fl),A((.10,-.75,.66),(.05,-.80,-.60),*fl),(.35,-.55,-.76),(.30,-.75,-.5),42,(0,-8,0)),          # crouch on the wall
   mk(A((.10,-.97,.20),(.05,-.93,-.36),(.1,-.75,.66),(0,.66,.75)),A((.10,-.97,-.05),(.05,-.90,-.45),(.1,-.80,.60),(0,.6,.8)),(.45,.55,.70),(.30,.85,.45),14,(0,-4,0)), # take-off
   mk(A((.12,-.45,.90),(.05,-.94,-.30),(.1,-.35,.94),(0,.94,.35)),A((.12,-.62,.78),(.05,-.72,-.70),(.1,-.6,.8),(0,.8,.6)),(.75,.52,.40),(.55,.80,.25),16,(0,8,0)),   # tuck
   mk(A((.10,-.93,.36),(.04,-.99,.10),(.1,.10,1),(0,1,-.1)),A((.10,-.80,.60),(.05,-.92,-.40),(.1,-.2,1),(0,1,.2)),(.80,.30,.45),(.55,.62,.55),14,(0,14,0)),              # reach
   mk(A((.08,-.96,.26),(.03,-1,-.04),*fl),A((.10,-.66,.75),(.05,-.93,-.36),(.1,-.1,1),(0,1,.1)),(.70,-.05,.70),(.50,.20,.84),20,(0,10,0)),                                  # one foot, hard
   mk(A((.12,-.52,.85),(.04,-.88,-.46),*fl),A((.14,-.30,.95),(.05,-.90,-.42),*fl),(.55,-.62,.55),(.30,-.60,.75),46,(0,2,0))]                                               # deep
def mix_(a,b,k):
    o={}
    for n in a:
        x,y=a[n],b[n]
        if n[:2] in('ft','ha'):o[n]=(slerpd(x[0],y[0],k),slerpd(x[1],y[1],k))
        elif n[:2] in('ul','ll','ua','la'):o[n]=slerpd(x,y,k)
        elif np.isscalar(x):o[n]=x*(1-k)+y*k
        else:o[n]=tuple(np.array(x,float)*(1-k)+np.array(y,float)*k)
    return o
US=[0,.5,1,1.5,2,2.5,3,3.5,4,4.5,5]
RJ=rot(-64,5)
def frame_j(u,scale=17,w=300,h=340,lid=0.,smile=0.,R=RJ):
    i=min(len(K)-2,int(u));P=mix_(K[i],K[i+1],u-i);S,I=kid(P,lid=lid,smile=smile,ln=1);V=I['V'];fv=V[np.unique(F_LEG)];low=fv[fv[:,1].argmin()]
    rt=I['HD']['root'];c=np.array([rt[0],rt[1]+1.0,rt[2]]);d,q=shotB(S,scale,c,w=w,h=h,R=R,lid=lid,smile=smile);a=rgb(d);p=(low-c)@R.T*scale;a['foot']=(w/2+p[0],h/2-p[1]);return a
if __name__=='__main__':
    o=[frame_j(u,lid=.8 if u>=4 else 0,smile=.7 if u<3 else 0) for u in US];pickle.dump(o,open('a/jump.pkl','wb'))
    r=[np.where(a['m'][...,None],a['im'],90)[:,30:270] for a in o];r.append(r[0]*0);cv2.imwrite('p.png',np.concatenate([np.concatenate(r[:6],1),np.concatenate(r[6:],1)],0)[...,::-1].astype(np.uint8))
