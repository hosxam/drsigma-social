"""the woman: series body kit, her own clothes. coral scarf, olive dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
src=open('/home/claude/px/vid/stucktraveller/person.py').read().rsplit('if __name__',1)[0]
src=src.replace("04161a 08262a 0c3a3c 125050 1a6a66 26847c 3a9e92 5cb8a8 88d0c0 b8e6da e8faf4","2c0a0c 4c1214 761e1a a23020 c8482c e2643e f08458 f8a67c fcc6a4 fee2cc fff6ec").replace("3a1a10 5c2c16 82421c a85c24 c87830 de9440 eeb058 f8ca7c fce0a8 fff0d0 ffffff","0c1a12 142a1a 1e3e24 2a5430 3a6c3c 50864c 6ca062 8eb880 b2d0a2 d6e6c8 f4faec").replace("021014 061c20 0a2c30 103e40 185250 226662 307c74 48948a 6cb0a2 9accbe d0ece2","1c0608 320c0e 4e1412 70201a 943024 b04632 c86248 dc8468 eca88e f6ccb8 fdeee4")
exec(src)
_ar2=arms;_M=np.array([-1.,1,1])
def arms(v):return _ar2(v*_M)*_M          # pain on her right
A_='/home/claude/px/vid/lampcord/a/'
if __name__=='__main__':
    t=time.time()
    if 'face' in sys.argv:
        o=[]
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(.004,.685,0),yaw=-14,pitch=0,aon=14,deform=hijab));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(time.time()-t,flush=True)
        pickle.dump(o,open(A_+'face.pkl','wb'))
    if 'body' in sys.argv:
        o=[]
        for i in range(10):
            q=i/9;FK[0]=min(1,q*1.6);d=headfix(body(44*q,0,20*q,w=400,h=520,ext=1.10,cen=(.01,.40,0),yaw=30,aol=.06,aon=12),44*q,20*q,1-.6*q,.1+1.1*q);o.append((d['im'],d['m'],[float(x) for x in d['pix'](bend(np.array([[-.062,.06,.085]]),44*q,0)[0])]));print(i,time.time()-t,flush=True)
        pickle.dump(o,open(A_+'body.pkl','wb'))
    if 'lean' in sys.argv:
        o=[]
        for i in range(3):
            FK[0]=1;p=58+i*4;d=headfix(body(p,0,18+4*i,w=300,h=520,ext=1.15,cen=(0,.44,.36),yaw=66,aol=.06,aon=12),p,18+4*i,.3,1.2);o.append((d['im'],d['m']));print('l',i,time.time()-t,flush=True)
        pickle.dump(o,open(A_+'lean.pkl','wb'))

    if 'calm' in sys.argv:
        _p=paint
        def paint(*a,**k):k['smile']=.9;return _p(*a,**k)
        FK[0]=0;d=headfix(body(0,0,2,w=400,h=520,ext=1.10,cen=(.01,.40,0),yaw=30,aol=.06,aon=12),0,2,.85,0.);pickle.dump((d['im'],d['m'],[0,0]),open(A_+'calm.pkl','wb'))
