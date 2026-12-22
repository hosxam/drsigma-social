"""our baby: same infant head as the sock film, own suit colours, small smile, face turned to the mother"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sockbowel')
src=open('/home/claude/px/vid/sockbowel/bake_baby.py').read().split("if __name__=='__main__'")[0]
src=src.replace("sm=h&(np.abs(y-my)<.011)","sm=h&(np.abs(y-my-SMI*x*x)<.011)").replace("up=.125*","up=SMI*x*x+.125*").replace("lo=-.105*","lo=SMI*x*x-.105*")
SMI=.45
exec(src)
OUT='/home/claude/px/vid/saltykiss/assets_local/'
PAL[SUIT]=hx('20303a 3c5a66 5e8690 86aeb2 aed0ce d0e6e0 ecf6f0 fcfffc');PAL[TRIM]=hx('5a1e24 8e343a c0565a de8280 f2b0a8 fcdcd2')
def sc(w,h_,**k):
    global W,H
    W,H=w,h_;return k
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for a,k in(((0,1,0,0,0,18,6,0),dict(scale=62,c=(0,5.5),lid=1)),((0,0,0,0,0,0,0,0),dict(scale=78,c=(0,4.9),lid=0)),((0,0,.0,0,0,20,8,0),dict(scale=62,c=(0,5.5),gaze=(.1,.15),lid=0))):
            d=shade(scene(*a),k['scale'],k['c'],gaze=k.get('gaze',(0,0)),aon=8,lid=k['lid']);im=color(d['pid'],d['v']/255.,PAL);im[d['pid']==255]=(90,60,80);o.append(im)
        cv2.imwrite('/tmp/sk/b.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        J=dict(kiss=[(0,l,0,0,0,18,6,0) for l in(0,.55,1)],body=[(0,l,0,i/4,.5,0,0,0) for i in range(4) for l in(0,1)],wide=[(0,l,0,0,0,0,0,0) for l in(0,.55,1)],face=[(0,l,0,0,0,0,0,0) for l in(0,.55,1)])
        K=dict(kiss=dict(scale=66,c=(0,7.75)),body=dict(scale=74,c=(0,5.2)),wide=dict(scale=56,c=(0,5.35)),face=dict(scale=92,c=(0,6.95)));o={}
        for k,L in J.items():
            o[k]=[]
            for a in L:o[k].append(shade(scene(*a),K[k]['scale'],K[k]['c'],gaze=(.12,.18) if k=='kiss' else (0,0),aon=14,lid=a[1]))
            print(k,flush=True)
        for L in o.values():
            for d in L:d.pop('cheek')
        o['PAL']=PAL;pickle.dump(o,open(OUT+'baby.pkl','wb'))
