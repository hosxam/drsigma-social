"""ibuprofen tablet and box, lithium capsule, 7-day pill box, blood tube, empty water bottle, thermometer"""
import sys;sys.path.insert(0,'/home/claude/px/vid/kneepill')
src=open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().replace('vid/mondaytablet','vid/kneepill').split("if __name__")[0]
exec(src)
P['cor']=hx('3a0a08 621610 922a1c bc442c dc6642 f08c62 faac84 fdcaa8 fee2cc fff4ea ffffff');P['vio']=hx('140a34 22145a 342486 4a3aae 6456cc 8278e0 a29cee c2bef6 dedcfb f2f2fe ffffff');P['bld']=hx('1c0408 380810 5c0e1a 841826 a82834 c43e46 da5e60 ea8682 f6b0a8 fcd8d0 ffffff')
P['lem']=hx('5a3a08 885c10 b8841c dca830 f2c84c fadc70 feea98 fff4c0 fffbe0 ffffff ffffff')
def caplet():
    m=T(sph,s=(1,1,1));v=np.asarray(m.vertices);x=v[:,0]*.36+np.sign(v[:,0])*.30*np.clip(np.abs(v[:,0])*6,0,1);q=np.stack([x,v[:,1]*.36,np.sign(v[:,2])*np.abs(v[:,2])**.7*.20],1);return tm.Trimesh(q,m.faces,process=False)
def capsule():
    def half(s):
        R=.24*(1.05 if s>0 else 1);pr=[(.001,.62)]+[(R*np.sin(a),.62-R+R*np.cos(a)) for a in np.linspace(.15,np.pi/2,14)]+[(R,-.04 if s>0 else .0)]
        m=lathe([(r,y*s) for r,y in pr],60,'y');m.fix_normals();return T(m,R=np.array([[0,1,0],[-1,0,0],[0,0,1.]]))
    return [(half(1),'vio','cartilage'),(half(-1),'white','cartilage')]
def week():
    q=[(box(3.0,.62,.30,r=.08),'blue','cartilage')];ld=[];lt=[]
    for i in range(7):ld.append(T(box(.37,.50,.05,r=.06),-1.26+i*.42,0,.17))
    return q+[(join(ld),'clear','cartilage')]
def tubeb():
    b=lathe([(.001,-1.05),(.10,-1.03),(.17,-.95),(.20,-.84),(.20,.62),(.18,.62),(.18,-.84)],50,'y');bl=lathe([(.001,-1.0),(.09,-.98),(.155,-.92),(.172,-.84),(.172,.18),(.001,.18)],50,'y');cp=lathe([(.001,.92),(.17,.92),(.225,.88),(.235,.60),(.215,.56),(.001,.56)],50,'y')
    return [(bl,'bld','cartilage'),(T(lathe([(.202,.62),(.204,.20)],50,'y')),'clear','cartilage'),(cp,'lem','cartilage'),(T(lathe([(.206,-.02),(.206,-.66)],50,'y')),'white','x')]
def bottle():
    pr=[(.001,-1.0),(.30,-1.0),(.36,-.95)]+[(.36+.014*np.cos(y*34),y) for y in np.linspace(-.88,.28,40)]+[(.34,.42),(.24,.62),(.13,.74),(.12,.90),(.14,.91),(.14,.95),(.12,.95),(.12,1.02),(.10,1.02)]
    return [(lathe(pr,70,'y'),'clear','cartilage'),(lathe([(.366,-.42),(.372,-.40),(.372,-.02),(.366,.0)],70,'y'),'blue','cartilage')]
def thermo():
    b=box(.40,2.0,.18,r=.19);w=T(box(.26,.62,.03,r=.05),0,.38,.10);bt=T(lathe([(.001,.04),(.08,.04),(.10,0)],30),0,-.18,.09);tp=T(lathe([(.001,-1.52),(.05,-1.50),(.07,-1.42),(.07,-1.18),(.09,-1.10),(.12,-.92)],36,'y'));return [(b,'white','cartilage'),(w,'dark','x'),(bt,'cor','cartilage'),(tp,'steel','cartilage')]
o={}
o['ibu']=[shot([(T(caplet(),R=rotz(a)@Rx(tx)),'cor','cartilage')],w=200,h=160,ext=1.75) for a,tx in((-24,0),(10,-35),(50,-62),(95,-50),(140,-28),(-24,-20))]
o['li']=[shot([(T(m,R=rotz(a)),p,s) for m,p,s in capsule()],w=200,h=160,ext=1.75) for a in(-24,20,65)]
bx=box(1.72,.92,.50,r=.03);d=shot([(bx,'white','bone'),(T(box(1.725,.20,.505,r=.02),0,-.28,0),'cor','bone'),(T(box(.24,.24,.505,r=.05),-.66,.24,.004),'cor','bone')],w=300,h=200,ext=1.60,yaw=-18,pitch=16);d['fr']=[tuple(float(v) for v in d['pix'](np.array(q))) for q in((-.5,.24,.26),(.8,.24,.26),(-.8,-.08,.26),(.8,-.08,.26))];o['box']=d
d=shot(week(),w=300,h=110,ext=1.16,yaw=0,pitch=18);d['c']=[tuple(float(v) for v in d['pix'](np.array((-1.26+i*.42,0,.2)))) for i in range(7)];o['week']=d
o['tube']=shot(tubeb(),w=110,h=360,ext=2.2,cen=(0,-.06,0),yaw=0,pitch=6);o['bot']=shot(bottle(),w=170,h=400,ext=2.25,cen=(0,0,0),yaw=0,pitch=8);d=shot(thermo(),w=110,h=400,ext=2.75,cen=(0,-.25,0),yaw=0,pitch=0);d['w']=tuple(float(v) for v in d['pix'](np.array((0,.38,.1))));o['th']=d
def L(d):return [L(q) for q in d] if isinstance(d,list) else {k:v for k,v in d.items() if k!='pix'}
pickle.dump({k:L(v) for k,v in o.items()},open('/home/claude/px/vid/kneepill/a/prop.pkl','wb'));print(o['box']['fr'],o['th']['w'],o['week']['c'][0])
show([o['ibu'][0],o['ibu'][2],o['li'][0],o['box'],o['week'],o['tube'],o['bot'],o['th']],'/home/claude/px/vid/kneepill/t/p.png',bg=(60,90,90),k=1)
