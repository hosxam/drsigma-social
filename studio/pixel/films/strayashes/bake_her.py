"""her, close up: vermilion scarf, ash dress, pain in the face"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
src=re.sub(r"HJ=hx\('.*?'\)","HJ=hx('2a0606 4a0c08 72160c 9c2412 c4381a e2542a f27644 fa9c66 fdc08e fee0ba fff4e0')",src);src=re.sub(r"GN=hx\('.*?'\)","GN=hx('16141c 24222c 36333e 4a4753 615d6a 7a7682 95919b b0adb4 cac7ca e0dedd f4f2ee')",src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('12101a 1e1b28 2e2a38 413c4a 575160 6e6876 888290 a39eaa beb9c2 d8d5da f0eef0')",src)
src=src.replace("'skin','skin',B(tuck)","SK_,'skin',B(tuck)")
SK_="x"
exec(src)
SK_=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
sys.path.insert(0,'/home/claude/px/vid/strayashes');from facepe_s import paint
def shape(v,n):
    """her own face: a little longer and slimmer than the series model"""
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.055*w)-.006;v[:,1]+=.05*(v[:,1]-.752)*w*(v[:,1]<.752)
    return v
if __name__=='__main__':
    d=fix(sprite([('skinf','.',SK_,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.665,0),yaw=-12,pitch=6,aon=14,deform=lambda v,n:shape(hijab(v,n),n)))
    pickle.dump(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)),open('/home/claude/px/vid/strayashes/a/her.pkl','wb'))
    show([dict(im=paint(d['im'],d['P'],d['face'],**k),m=d['m']) for k in(dict(o=.12,worry=1.2,tired=.6),dict(o=.55,worry=1.2,tired=.7),dict(o=.9,worry=.2,tired=.4,smile=.3))],'/home/claude/px/vid/strayashes/t/her.png',k=1.4,bg=(60,70,100))
