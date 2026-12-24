"""the woman: series body kit, her own clothes. lilac scarf, berry dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
src=open('/home/claude/px/vid/stucktraveller/person.py').read().rsplit('if __name__',1)[0]
def rp(a,b):
    global src;assert a in src,a;src=src.replace(a,b)
rp("04161a 08262a 0c3a3c 125050 1a6a66 26847c 3a9e92 5cb8a8 88d0c0 b8e6da e8faf4","1a1638 28225a 3a327c 50469c 685eb8 8278ce 9c94de b6b0ea cecaf4 e4e2fa f8f8ff")
rp("3a1a10 5c2c16 82421c a85c24 c87830 de9440 eeb058 f8ca7c fce0a8 fff0d0 ffffff","24061a 440c2e 681644 8a225a ac3270 c64a86 da689c ea8cb4 f4b2cc fbd6e4 fff2f8")
rp("021014 061c20 0a2c30 103e40 185250 226662 307c74 48948a 6cb0a2 9accbe d0ece2","0e0c24 1a163c 2a2458 3c3474 50468e 665ca4 7e76b8 9890ca b4aeda d0cce8 ecebf8")
rp('u=np.array([-.60,-.62,.50])','u=np.array([-.74,-.36,.55])')
exec(src)
A_='/home/claude/px/vid/latebubble/a/';W_='/home/claude/px/vid/latebubble/w/'
def bust(nd,yaw,eye,worry,gaze,smile=0.,w=300,h=520,ext=.56,cen=(0,.60,0),pale=0.):
    global paint;p0=paint
    def paint(*a,**k):k['smile']=smile;return p0(*a,**k)
    d=headfix(body(0,0,nd,w=w,h=h,ext=ext,cen=cen,yaw=yaw,aol=.05,aon=14),0,nd,eye,worry,gaze,pale);paint=p0;return d['im'],d['m']
if __name__=='__main__':
    t=time.time();A=sys.argv[1:]
    if 'look' in A:
        o={}
        for n,a in dict(wide=(-9,38,.98,.95,(.22,.16)),blink=(-9,38,.10,.8,(.2,.1)),neu=(-9,38,.78,.35,(.22,.16)),smi=(-9,38,.66,0.,(.22,.14),.95),smib=(-9,38,.10,0.,(.2,.1),.95)).items():o[n]=bust(*a);print(n,time.time()-t,flush=True)
        pickle.dump(o,open(A_+'look.pkl','wb'));show([dict(im=x,m=m) for x,m in o.values()],W_+'look.png',k=1,bg=(150,200,180))
    if 'face' in A:
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.40,cen=(-.004,.690,0),yaw=-8,pitch=0,aon=14,deform=hijab));pickle.dump(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)),open(A_+'face.pkl','wb'))
        show([dict(im=paint(d['im'],d['P'],d['face'],.95,.9,(0,0)),m=d['m']),dict(im=paint(d['im'],d['P'],d['face'],.75,.1,(0,0),smile=.7),m=d['m'])],W_+'face.png',k=1,bg=(150,200,180));print(time.time()-t)
    if 'body' in A:
        o=[]
        for i in range(8):
            q=i/7;FK[0]=min(1,q*1.6);d=headfix(body(27*q,0,16*q,w=400,h=520,ext=1.10,cen=(.01,.40,0),yaw=24,aol=.06,aon=12),27*q,16*q,.75-.5*q,.1+1.1*q);o.append((d['im'],d['m'],[float(x) for x in d['pix'](bend(np.array([[.030,.150,.10]]),27*q,0)[0])]));print(i,time.time()-t,flush=True)
        pickle.dump(o,open(A_+'body.pkl','wb'));show([dict(im=x[0],m=x[1]) for x in(o[0],o[3],o[7])],W_+'body.png',k=1,bg=(150,200,180))
