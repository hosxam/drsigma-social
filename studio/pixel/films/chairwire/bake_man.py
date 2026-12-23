from scene import *
D=pickle.load(open(A_+'pose.pkl','rb'));SL,AW=D['SL'],D['AW'];t0=time.time()
def mixt(a,b,k):
    o=mix(a,b,k)
    for q in('twL','twR','wrL','wrR','fiL','fiR'):o[q]=float(a.get(q,0))*(1-k)+float(b.get(q,0))*k
    return o
ez=lambda k:k*k*(3-2*k)
def pt(d,cam,P):
    f=poser(P);g=lambda q:tuple(float(a) for a in proj(cam,f(np.array([q],float),'h_skinc'))[0,:2]);return dict(wr=g(ejL+axL*.215),hand=g(ejL+axL*.31),wrR=g((ejL+axL*.31)*np.array([-1,1,1])),clk=tuple(float(a) for a in proj(cam,np.array([CLK[0],CLK[1],ZW+.056]))[:2]),ppm=cam['ppm'])
def go(P,cam,**f):d=shot(P,cam,12,**f);o=fin(d);o['pt']=pt(d,cam,P);return o
DR=dict(wrL=66.,fiL=28.,wrR=-48.,fiR=-6.)
def wake(q):
    """0 asleep .. 1 both arms up, left hand hanging"""
    k=ez(min(1,q/.72));P=mixt(SL,AW,k);P['wrR']=-48*ez(cl_((q-.35)/.4));P['fiR']=-6.
    f=ez(cl_((q-.30)/.36));b=math.sin(cl_((q-.62)/.38)*math.pi*2)*5*(q>.62);P['wrL']=20+46*f+b;P['fiL']=10+18*f+b*.6;return P
SLW=dict(SL,wrL=20.,fiL=10.)
B={}
B['wake']=lambda:[go(wake(q),CH,o=0 if q<.25 else 1.2,mouth=.25*(q>.5),brow=1*(q>.4)) for q in np.linspace(0,1,13)]
B['hang']=lambda:[go(dict(mixt(AW,dict(AW,waist=(4,0,1),neck=(14,8,0)),k),**dict(DR,wrL=66-9*k,fiL=28-6*k)),CH,o=1.1,mouth=.1,brow=1) for k in(0,.33,.66,1)]
B['look']=lambda:[go(dict(AW,**dict(DR,neck=(12,24*k,-4*k),wrL=66-7*(i%2))),CH,o=1.1,mouth=.15,brow=1) for i,k in enumerate((.5,1,1))]
B['sleep']=lambda:[go(dict(SLW,waist=(6+2.2*k,4,-9),neck=(30-2.5*k,8,-24)),CH,o=0) for k in(0,.33,.66,1)]
B['wide']=lambda:[go(dict(SLW,waist=(6+2.2*k,4,-9),neck=(30-2.5*k,8,-24)),CW,o=0) for k in(0,.33,.66,1)]
B['doze']=lambda:[go(mixt(dict(AW,**dict(DR,wrR=-10.,fiR=5.)),SLW,ez(q)),CH,o=1.1*(q<.3)) for q in np.linspace(0,1,10)]
if __name__=='__main__':
    for k in sys.argv[1:] or B:
        o=B[k]();pickle.dump(o,open(A_+k+'.pkl','wb'));print(k,len(o),round(time.time()-t0),flush=True)
        cv2.imwrite(A_+f'p_{k}.png',np.concatenate([(x['n'] if k in('wide','sleep') else x['a']) for x in o],1)[...,::-1])
