import kid as K,pickle,cv2,numpy as np
A='/home/claude/px/vid/whitesand/a/'
ST=pickle.load(open(A+'stand.pkl','rb'));o=[]
for i,s in enumerate(ST):
    f=K.face_('boy',0,lid=(-.15,1)[0],turn=3*i,scale=43,c=(0,2.52),aon=16);k=f['m']&(f['ry']>-8)|f['m']&(np.arange(520)[:,None]<108)
    im=s['im'].copy();m=s['m'].copy();ry=s['ry'].copy();rn=s['rn'].copy();old=m&(s['y']>.655);im[old]=0;m[old]=False;ry[old]=-9
    k&=~((np.arange(520)[:,None]>97)&(np.abs(np.arange(300)-150)>27)[None])
    sh=(im[...,0]>im[...,2]*1.6)&m&(s['y']<.7)&(ry<-8);t=sh&(s['y']>.315)&(s['y']<.395);g=(im@np.array([.3,.59,.11]))/210;P=K.TRIMS['boy'];im[t]=P[np.clip((g*len(P)).astype(int),0,len(P)-1)][t]
    k&=~(m&(s['y']<.60)&(np.arange(520)[:,None]>104));im[k]=f['im'][k];m|=k;h=k&(f['ry']>-8);ry[k]=-9;ry[h]=.70+(f['ry'][h]-6.2)*.115;rn[h]=f['rn'][h];R=lambda a:np.roll(a,46,0);o.append(dict(im=R(im),m=R(m),ry=R(ry),rn=R(rn)))
pickle.dump(o,open(A+'stand2.pkl','wb'))
M=[K.face_('boy',0,lid=l,mask=True,scale=66,c=(0,6.6),aon=16) for l in(-.15,1)];pickle.dump([dict(im=q['im'],m=q['m']) for q in M],open(A+'small.pkl','wb'))
a=[]
for q in o+M:
    b=q['im'].copy();b[~q['m']]=70;r=q['ry']
    if q is o[0]:k=(r>-1)&(q['rn']>.35)&(r>.1);b[k]=(b[k]*.5+np.array([200,30,40])*.5)
    a.append(b.astype(np.uint8))
cv2.imwrite(A+'../st4.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
