"""her, close up: about seventy, rose scarf, petrol dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
src=re.sub(r"HJ=hx\('.*?'\)","HJ=hx('3a121c 5a2230 7c3646 9c4e5c b86a74 ce888e dea6a8 ecc2c0 f6dcd8 fdf0ec ffffff')",src);src=re.sub(r"GN=hx\('.*?'\)","GN=hx('04121a 082030 0c3044 124258 1a566c 286c80 408496 609cac 88b6c2 b6d2da e2eef2')",src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('2a0c14 46181f 642a36 824050 9c5662 b4707a c88e94 daacae eacac8 f6e6e2 fffaf8')",src)
src=src.replace("'skin','skin',B(tuck)","SK_,'skin',B(tuck)");SK_="x"
exec(src)
SK_=hx('2c100e 4c2218 70382a 94543e b47456 cc9070 e0ac8a eec8a6 f8e0c4 fff2e2 ffffff')
sys.path.insert(0,'/home/claude/px/vid/quietbeams');from old import paint
def shape(v,n):
    v=np.array(v,float)
    if n!='tunic':
        w=np.clip((v[:,1]-.60)/.05,0,1);x,y,z=v.T;v[:,0]=(x+.006)*(1-.02*w)-.006;f=np.clip((z+.02)/.05,0,1)
        jl=np.exp(-(((np.abs(x+.006)-.046)/.018)**2+((y-.690)/.018)**2))*f;v[:,1]-=.0055*jl;v[:,2]+=.002*jl;ck=np.exp(-(((np.abs(x+.006)-.044)/.016)**2+((y-.722)/.016)**2))*f;v[:,2]-=.0045*ck
    return v
if __name__=='__main__':
    d=fix(sprite([('skinf','.',SK_,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.670,0),yaw=10,pitch=3,aon=14,deform=lambda v,n:shape(hijab(v,n),n)))
    o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));pickle.dump(o,open('/home/claude/px/vid/quietbeams/a/her.pkl','wb'))
    show([dict(im=paint(d['im'],d['P'],d['face'],**k),m=d['m']) for k in(dict(o=.62,smile=.5),dict(o=.60,worry=.9),dict(o=.12,smile=.4))],'/home/claude/px/vid/quietbeams/t/her.png',k=1.6,bg=(150,104,72))
