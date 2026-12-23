"""real liver, small bowel and colon (HRA meshes) in one frame + torso x-ray frame; portal vein modelled between them; whole liver healthy / failing"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
src=open('/home/claude/px/vid/yellowlunch/geo_q.py').read().split("HIL=np")[0];exec(src)
Q='/home/claude/px/vid/yellowlunch/'
LV=hx('200810 40101a 641c22 8a2e2c ac4638 c86048 de8060 eea684 f8caae fde6d4 ffffff');SICK=hx('0c0a10 1c1620 302634 463a4a 5e5062 76687a 908294 aa9eae c6bcc8 e0dae2 ffffff')
GL=hx('0c0a2a 161440 24205e 342f80 4a44a2 6660c0 8680d8 a8a4ea ccc8f8 e6e4fe ffffff');PINK=hx('2a0a1c 4e1630 762848 9c4062 c05c7c d87c96 e89eb0 f4c0ca fcdce0 fff2f2 ffffff')
VE=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff')
LIVN='capsule|round|falci|caudate|porta|bare|quadrate|lobe'
kp=lambda d:dict(im=d['im'],m=d['m'],view=d['view'])
if __name__=='__main__':
    print([n for n in O.names('sbowel')],[n for n in O.names('liver')][:30],[n for n in O.names('colon')][:12])
    sb=trimesh.util.concatenate([m for n,m in O._load('sbowel')]);print('sb',sb.bounds);lm=trimesh.util.concatenate([m for n,m in O._load('liver') if re.search(LIVN,n)]);print('lv',lm.bounds)
    PV=[(.012,.19,.070),(.008,.235,.062),(.000,.285,.058),(-.012,.325,.054),(-.030,.360,.045),(-.045,.385,.040)]
    br=[[PV[-2],(-.055,.395,.045),(-.085,.410,.045),(-.105,.430,.04)],[PV[-2],(-.02,.39,.05),(.01,.41,.055),(.03,.42,.055)],[(.012,.19,.07),(.03,.165,.08),(.05,.14,.09)],[(.012,.19,.07),(-.01,.16,.08),(-.04,.13,.09)],[(.008,.235,.062),(.035,.215,.075),(.06,.20,.08)]]
    O._C['pv']=[('p',trimesh.util.concatenate([tube(np.array(PV),np.linspace(.0050,.0065,6),cap=False)[0]]+[tube(np.array(b),np.linspace(.0045,.0025,len(b)))[0] for b in br]))]
    o={}
    for n,K in(('gut',dict(w=300,h=520,ext=.47,cen=(-.005,.29,.03),yaw=0,pitch=-6,aon=14)),('body',dict(w=300,h=520,ext=.75,cen=(0,.545,0),yaw=0,pitch=-6,aon=12)),('one',dict(w=300,h=520,ext=.36,cen=(-.037,.40,.03),yaw=0,pitch=-8,aon=18))):
        L=('liver',LIVN,LV,'lobe');q=dict(liv=kp(sprite([L],**K)),livs=kp(sprite([('liver',LIVN,SICK,'lobe')],**K)))
        if n!='one':q.update(livg=kp(sprite([('liver',LIVN,GL,'lobe')],**K)),sb=kp(sprite([('sbowel','.',PINK,'tube')],**K)),co=kp(sprite([('colon','.',GL,'haustra')],**K)),pv=kp(sprite([('pv','.',VE,'wet')],**K)))
        pix=sprite([('pv','.',VE,'x')],**dict(K,aon=1))['pix'];q['pv_p']=[tuple(float(x) for x in pix(np.array(p,float))) for p in PV];q['br']=[[tuple(float(x) for x in pix(np.array(p,float))) for p in b] for b in br];o[n]=q;print(n,q['pv_p'],flush=True)
    pickle.dump(o,open(Q+'a/org.pkl','wb'));show([o['gut'][k] for k in('liv','livg','sb','co','pv')]+[o['body']['liv'],o['one']['liv'],o['one']['livs']],Q+'t/org.png',k=1)
