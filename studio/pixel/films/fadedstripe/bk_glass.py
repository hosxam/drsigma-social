"""front view inside his head: ghost cortex, striatum, thalamus, stripe; and the pathway points"""
from bk_brain import *
R=nview(-24,14);C_=np.array([.0,.838,.005]);PPM=2050.;W_,H_=300,400
def parts(rx,pal,st='smooth',aon=14):
    d=sprite([('brain',rx,pal,st)],W_,H_,ext=H_/PPM,cen=C_,yaw=-24,pitch=14,aon=aon,aol=.012,edge=.002);z=(d['P']-C_)@R[2];return dict(im=d['im'],m=d['m'],z=np.where(d['m'],z,-9).astype(np.float32),pix=d['pix'],pid=d['pid'],names=d['names'])
if __name__=='__main__':
    o={}
    a=parts('gyrus|lobule|cuneus|pole|cerebell|insul|operculum|planum','brain','brain',10);R0=sprite([('brain','gyrus|lobule|cuneus|pole|cerebell|operculum|planum','brain','brain')],W_,H_,ext=H_/PPM,cen=C_,yaw=-24,pitch=14,aon=2);nm=np.array(R0['names']+[''])[R0['pid']]
    o['ctx']=dict(im=a['im'],m=a['m'],motor={s:np.char.find(nm.astype(str),'precentral_gyrus_'+s)>=0 for s in 'LR'})
    STR=hx('241040 3c1c64 582c88 7844a8 985ec4 b680d8 d0a4e8 e6c8f4 f6e6fc ffffff');THA=hx('0a2434 103c4e 1a586a 287888 3e98a2 60b6ba 8cd0ce b8e6e0 e0f6f0 ffffff');NIG=hx('0a0406 180c0e 281614 3a221a 4e3020 664028 805434 9a6c46 b88c64 d8b890')
    for k,rx,p in(('str','head_of_caudate|body_of_caudate|tail_of_caudate|Allen_putamen|accumb',STR),('gp','pallidus',hx('2a1020 4c1e38 702e50 944468 b46080 cc829a e0a6b6 f0c8d0 fce8ea ffffff')),('tha','Allen_thalamus|subthal',THA),('nig','substantia_nigra',NIG),('stem','pons|medulla|peduncle|midbrain_teg|collic|olive',hx('16203c 243258 36487a 4c649a 6884b6 88a4cc a8c0de c8d8ec e4eef6 ffffff'))):
        d=parts(rx,p);o[k]=dict(im=d['im'],m=d['m'],z=d['z'])
    cen=lambda n:[m for q,m in B if q==n][0].vertices.mean(0)
    P={}
    for s in 'LR':
        sg=1 if s=='R' else -1;N=cen('substantia_nigra_'+s);pu=cen('putamen_'+s);ca=cen('head_of_caudate_'+s);gp=cen('internal_segment_of_globus_pallidus_'+s);th=cen('ventral_lateral_nucleus_of_thalamus_'+s);mc=[m for q,m in B if q=='precentral_gyrus_'+s][0].vertices;mc=mc[(mc[:,1]>.872)&(np.abs(mc[:,0])>.026)&(np.abs(mc[:,0])<.045)];mc=mc[mc[:,1]>np.percentile(mc[:,1],80)].mean(0)
        f=lambda q:tuple(float(a) for a in ((np.asarray(q)-C_)@R.T)[:2]*np.array([PPM,-PPM])+np.array([W_/2,H_/2]))
        way=[N,N+(np.array([.010*sg,.006,.004])),gp+np.array([.004*sg,-.004,0]),pu]
        way2=[N,N+(np.array([.006*sg,.010,.006])),(gp+ca)/2+np.array([0,-.004,.004]),ca]
        P[s]=dict(nig=f(N),put=f(pu),cau=f(ca),gp=f(gp),tha=f(th),mot=f(mc),w1=[f(q) for q in way],w2=[f(q) for q in way2])
    o['P']=P;pickle.dump(o,open(OUT+'a/glass.pkl','wb'),4);print(P)
    im=np.full((H_,W_,3),(14,18,44),np.uint8);a=o['ctx'];g=(a['im']@np.array([.3,.59,.11])/255)[...,None];k=a['m']&(BB(H_,W_)+.5<.55);im[k]=(g*np.array([90,130,220])+np.array([10,16,50]))[k].astype(np.uint8)
    for k in('stem','tha','str','gp','nig'):im[o[k]['m']]=o[k]['im'][o[k]['m']]
    for s in 'LR':
        cv2.polylines(im,[np.array(P[s]['w1'],np.int32)],False,(255,210,80),1);cv2.circle(im,tuple(int(v) for v in P[s]['mot']),4,(255,60,60),-1)
    cv2.imwrite(OUT+'t/glass.png',cv2.resize(np.concatenate([im,a['im']],1),None,fx=2,fy=2,interpolation=0)[...,::-1])
