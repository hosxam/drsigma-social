"""her: face close up (worried, calm, blink) and the same woman as blue glass with the real heart, aorta and neck arteries inside"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
import geope
from geope import *
from facepe import paint
import time,pickle;t0=time.time();HERE='/home/claude/px/vid/stillpond/'
D=HERE+'a/'
src=open('/home/claude/px/vid/kettleclock/bk_face.py').read();exec(src[src.index('def shp(old)'):src.index('def face(old')]);_a=src[src.index('def seg('):src.index('def glasses')].replace('(1-.46*L[...,None])+np.array([70,26,26])*.10*L[...,None]','(1-.34*L[...,None])+np.array([150,64,44])*.16*L[...,None]');exec(_a)
S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff');IV=hx('3a2a40 5e4c62 847284 a8989e c6b8b4 dccfc4 ebe1d4 f5eee2 fbf7ee fffdf8 ffffff')
CB=hx('060a2c 0c164a 14266c 1e3a90 2c52b4 4470d0 6692e2 90b4ee bad2f6 dce8fc ffffff');geope.TUc=hx('1c2038 303656 4a5074 666c92 848aae a2a8c6 bec4da d8dcea ecEEf6 f8f9fc ffffff')
g=shp(True);LAYW=[('skinf','.',S1,'skin'),('hijab','.',IV,'x'),(D+'tunic.glb','.',CB,'skin',drape)]
def fc():
    d=fix(sprite(LAYW,300,520,ext=.40,cen=(-.004,.675,0),yaw=0,pitch=1,aon=18,deform=lambda v,n:g(hijab(v,n),n)));P=d['P'].astype(float);o=[]
    for e,w,s,gz in((.95,.75,-.08,(0,0)),(.08,.75,-.08,(0,0)),(.95,.7,-.12,(-.12,-.10)),(.95,0,.55,(0,0)),(.08,0,.55,(0,0))):o.append((age(paint(d['im'],P,d['face'],e,w,gz,1,0,s,0,.08),P,d['face']),d['m']))
    pickle.dump(o,open(D+'face.pkl','wb'));show([dict(im=a,m=m) for a,m in(o[0],o[1],o[3])],HERE+'t/face.png',k=1.3,bg=(240,170,120))
def gl():
    w,h=600,1040;kw=dict(ext=.66,cen=(.0,.565,0),yaw=0,pitch=0);SH=np.array([0,-.030,0])
    d=sprite(LAYW,w,h,aon=5,deform=lambda v,n:g(hijab(v,n),n),**kw);z=np.where(d['m'],d['P'][...,2],-.2)
    H2='/home/claude/px/mesh/h2.glb';BV='/home/claude/px/mesh/bv.glb';mv=lambda v:np.asarray(v)+SH
    LAY=[(H2,'left_ventricle|septum|right_ventricle','inflamed','lobe',mv),(H2,'cardiac_atrium','uterus','lobe',mv),(BV,'superior_vena_cava|inferior_vena_cava_a','vein','smooth',mv),(BV,'pulmonary_trunk|pulmonary_artery','vein','smooth',mv),(BV,'ascending_aorta|aortic_arch|descending_aorta_a|subclavian_artery|common_carotid|brachiocephalic_artery','artery','smooth',mv),(BV,'coronary_artery|descending_artery|marginal_branch|right_marginal|diagonal','artery','smooth',mv),(BV,'pulmonary_vein','artery','smooth',mv)]
    o=sprite(LAY,w,h,aon=14,aol=.02,edge=.004,**kw);br=sprite([('brain','(?<!atrium).*',P_['brain'],'brain',mv)],w,h,aon=8,aol=.012,**kw) if 0 else None
    pt=lambda q:tuple(float(a) for a in o['pix'](np.array(q)+SH))
    pts=dict(la=pt((.015,.495,.01)),laa=pt((.036,.512,.02)),lv=pt((.045,.465,.045)),av=pt((.008,.50,.03)),aa=pt((-.004,.53,.028)),arch=pt((.0,.562,.012)),cca=pt((.018,.585,.0)))
    for n,m in load(BV):
        if re.search('left_common_carotid|ascending_aorta|aortic_arch',n):v=np.asarray(m.vertices);print(n,v.min(0).round(3),v.max(0).round(3))
    pickle.dump(dict(sk=d['im'],m=d['m'],z=z.astype(np.float32),pid=d['pid'].astype(np.int8),o=o['im'],om=o['m'],opid=o['pid'].astype(np.int8),on=o['names'],pts=pts),open(D+'glass.pkl','wb'));show([d,o],HERE+'t/glass.png',k=.8)
if __name__=='__main__':
    if 'f' in sys.argv:fc()
    if 'g' in sys.argv:gl()
    print(time.time()-t0)
