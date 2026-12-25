"""our boy, 13: calm face, short dark hair, loose blue tee with one cream band, charcoal joggers, white trainers. Solid build, plain and kind."""
from boy import *
import cls as CL_
SC=.80;SX=1.0
CL_.S2=S2=.112;K.KA=.20
Q.update(tee=hx('061034 0a1c52 102c78 1840a0 2658c4 3e78dc 5e98ea 86b8f4 b2d4fa dcecfe ffffff'),jog=hx('0c0c14 171822 242633 343746 464a5b 5a5f71 747a8b 949aa8 b8bdc7 dadde3 f6f7f9'),band=hx('4a3a34 6a564a 8a7462 a8927c c4ae96 d8c6ae e8dac4 f2e8d8 faf4ea ffffff ffffff'))
import cls
def _tow(P,V):
    P=dict(dict(sc=SC,sx=SX),**P);P.pop('hs',0);v=(np.asarray(V)-np.array([0,6.6,.1]))*S2+KC+[0,.004,0];v=v/np.array([P['sx'],1,1]);return poser(P)(v,'g_hair')
cls.tow=_tow;tow=_tow
# loose tee: ends at the hips over the joggers, hangs straight from the chest
def _tee(y1=-.165,fr=0.):
    m=shell(lambda c:(isarm(c)&(c[:,1]>.385))|(tors(c)&(c[:,1]>.36)&(c[:,1]<.662-.040*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.024-.014*ss_(v[:,1],.58,.655),10)
    ys=np.linspace(.50,y1,46);th=np.linspace(0,2*np.pi,72,endpoint=False);R_=[];sg=lambda q,p:np.sign(q)*np.abs(q)**p
    for y in ys:
        rx=np.interp(y,[-.165,0,.12,.22,.30,.38,.44,.50],[.268,.252,.222,.196,.183,.168,.156,.145]);rf=np.interp(y,[-.165,0,.12,.25,.38,.50],[.205,.190,.176,.160,.146,.110]);rb=np.interp(y,[-.165,0,.12,.25,.38,.50],[.176,.160,.134,.128,.130,.100]);h=ss_(np.array(y),.22,-.08);f=(.0055*np.sin(th*8+y*9)+.004*np.sin(th*13-y*14))*h
        c=np.cos(th);R_.append(np.stack([(rx+f)*sg(np.sin(th),.9),y+.11*ss_(-c,.0,.7)*ss_(-np.array(y),.0,.165)-fr*ss_(c,-.1,.5)*ss_(-np.array(y),.0,.165),np.where(c>0,rf,rb)*sg(c,.86)+f*np.sign(c)-.012],1))
    return cat(m,loft(R_))
RAW['t_tee']=_tee();RAW['s_tee']=_tee(.03);RAW['e_tee']=_tee(fr=.085);LK_.clear();LK_.append(('boy',0,1,'tee','jog',True,''))
def HP(P):P=dict(P);P.update({k:tuple(np.array(P.get(k,(0,0,0)),float)*P.get('hp',.45)) for k in('hipL','hipR')});return P
def lad(P,lid=OP if 0 else -.22,sm=0.,frown=0.,arm='k_arm',tee='t_tee'):
    import boy as BO;P=dict(dict(sc=SC,sx=SX),**P);skin=SKS[0];BO.FRN=frown
    o=[pose(arm,P,skin,'skin','skin'),pose('h_boot',P,Q['white'],'x'),pose(tee,HP(P) if tee=='t_tee' else P,Q['tee'],'cloth','h_shirt'),pose('h_trou',P,Q['jog'],'cloth')]+headp(P,'boy',lid=lid,sm=sm,hair=HRS[1],skin=skin);BO.FRN=0;return o
def paintl(d,**f):
    nm=np.array(d['names']+['']);A=d['A'];im=d['im'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac']
    s=(nm[d['pid']]=='h_shirt')&~d['e'];y=A[...,1];arm=np.abs(A[...,0])>armb(y);w=s&(np.abs(y-.475)<.030)&~arm&(np.abs(A[...,0])<.158);p=Q['band'];im[w]=p[np.clip(np.floor(np.clip(v+.10,0,.999)*11+b*.8),0,10).astype(int)][w];w=s&~arm&(np.abs(A[...,0])<.158)&(np.abs(np.abs(y-.475)-.038)<.0045);im[w]=(im[w]*.55).astype(np.uint8)
    j=(nm[d['pid']]=='h_trou')&~d['e'];w=j&(np.abs(np.abs(A[...,0])-.17)<.006)&(A[...,1]<-.05)&False;return d
def lshot(P,cam,extra=(),lid=-.22,sm=0.,frown=0.,gaze=(0,0),red=.18,aon=14,arm='k_arm',tee='t_tee',w=300,h=520,**k):
    d=CL_.shot(lad(P,lid,sm,frown,arm,tee)+list(extra),cam,w=w,h=h,i=0,f=dict(lid=min(lid,1.),red=red,gaze=gaze),aon=aon,edge=.012,**k);d=paintl(d)
    if d['ppm']*S2*SC<30:                      # small faces: a plain mouth
        nm=np.array(d['names']+['']);kf=(nm[d['pid']]=='k_face')&(d['A'][...,2]>1.);x,yy=d['A'][...,0],d['A'][...,1];px=1/(d['ppm']*S2*SC);b=np.tile(B8,(66,66))[:h,:w];v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];c=kf&(np.hypot(x/.36,(yy-6.60)/.17)<1);im=d['im'];im[c]=KH.SKC[np.clip(np.floor(np.clip(v-.02,0,.999)*9+b*.7),0,8).astype(int)][c];m=kf&(np.abs(x)<.22)&(np.abs(yy-6.60-(1.9 if sm else -1.3*frown)*(x*x-.02))<px*.52);im[m]=(122,40,42)
    return d
def curl_(m,s=-1,amt=1.):
    """close the fingers of one hand (rest pose), so it can hold a cone"""
    v=np.asarray(m.vertices).copy();f=np.array([s*.52,-.85,.0]);f/=np.linalg.norm(f);p0=np.array([s*.432,.030,.018]);h=np.array([0,0,1.]);l=np.cross(f,h);d=v-p0;q=d@f;z=d@h;w=d@l;k=(v[:,0]*s>.30)&(q>0)&(v[:,1]<.13);Rr=.026/amt;a=np.clip(q/Rr,0,2.9);e=q-a*Rr
    nz=Rr-(Rr-z)*np.cos(a)+e*np.sin(a);nq=(Rr-z)*np.sin(a)+e*np.cos(a);o=p0+nq[:,None]*f+nz[:,None]*h+w[:,None]*l;v[k]=o[k];return trimesh.Trimesh(v,m.faces,process=False)
RAW['c_arm']=curl_(RAW['k_arm'])
STD=dict(twL=80,twR=-80,root=(0,0,0),neck=(4,0,0),waist=(2,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0))
if __name__=='__main__':
    o=[]
    for P,cam in((STD,camera(0,3,250,(0,.04,0))),(dict(STD,rroot=(0,50,0)),camera(0,3,250,(0,.04,0)))):o.append(grab(lshot(P,cam,aon=6)))
    v=np.asarray(RAW['k_arm'].vertices);k=(v[:,0]<0)&(v[:,1]<.13);print(v[k].min(0),v[k].max(0));m=RAW['k_arm']
    for y in(0,90,-90):o.append(grab(render([(m,None,SKC,'skin','skin')],camera(y,0,1900,tuple((v[k].min(0)+v[k].max(0))/2)),aon=6)))
    sheetim(o,HERE+'t/lad.png',k=1.2)
