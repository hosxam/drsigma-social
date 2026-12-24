"""tablet, three plain boxes, tote bag (back and front half), breath bag, the little machine (8 frames)"""
import sys;sys.path[:0]=['/home/claude/px/vid/thincoat/k2']
src=open('/home/claude/px/vid/thincoat/k2/bk_prop.py').read().split("if __name__")[0]
i=src.find("\no={}");src=src if i<0 else src[:i]
exec(src)
OUT='/home/claude/px/vid/thincoat/'
P['must']=hx('3a1c04 5e3006 8c4e0a b46c10 d88e1c f0ac34 fac65a ffdb88 ffebb4 fff8dc ffffff');P['oak']=hx('1a0c14 32181c 4e2824 6c3c2c 8a5436 a87044 c28e58 d8ac76 eaca9c f8e4c4 fff6e4')
P['vio']=hx('120838 201058 341c80 4a2ca4 6440c4 7e5cdc 9a7eec b6a2f6 d2c6fc eae4ff ffffff');P['tab']=hx('08305a 0c4a88 1468b4 2488d4 44a6e8 6cc0f4 98d6fa c0e8fe e2f6ff ffffff ffffff');P['org']=hx('4a1404 7a2606 aa3e0a d45a14 ee7a2a fa9a4c ffba78 ffd6a8 ffecd2 fffaf0 ffffff')
def T2(m,**k):return T(m,**k)
def tablet():
    pr=[(.001,.17),(.50,.15),(.62,.10),(.66,.04),(.66,-.04),(.62,-.10),(.50,-.15),(.001,-.17)];return lathe(pr,60)
def tset(R):
    b=tablet();g=box(1.0,.045,.05,r=.02);return [(T(b,R=R),'tab','cartilage'),(T(T(g,z=.145),R=R),'navy','x')]
def Ry(a):a=np.radians(a);return np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
o={}
o['tab']=[shot(tset(Ry(ya)@Rx(tx)@rotz(rz)),w=130,h=130,ext=1.5) for ya,tx,rz in((18,-22,20),(50,-20,24),(74,-14,30),(120,-14,30),(-40,-24,10),(-10,-55,8))]
def bx(pal):
    d=shot([(box(1.72,.98,.50,r=.03),'white','bone'),(T(box(1.725,.24,.505,r=.02),0,-.30,0),pal,'bone'),(T(box(.20,.20,.505,r=.05),.68,.32,.004),pal,'bone')],w=220,h=160,ext=1.52,yaw=0,pitch=17);d['c']=tuple(float(v) for v in d['pix'](np.array((0,.10,.26))));return d
o['ibu'],o['nap'],o['asp']=bx('tab'),bx('mag'),bx('org')
# tote
def panel(z,w0=.86,w1=1.0,h=1.05,th=.05):
    b=tm.creation.box((2,h,th))
    for _ in range(5):b=b.subdivide()
    v=np.asarray(b.vertices).copy();k=(v[:,1]+h/2)/h;v[:,0]*=lp(w0,w1,k);v[:,2]+=z+(.17*np.sin(np.pi*np.clip(k,0,1))*np.cos(v[:,0]*1.2)+.020*np.sin(v[:,0]*9+4*k)*(1-k))*(1 if z>0 else -1);return tm.Trimesh(v,b.faces,process=False)
lp=lambda a,b,k:a+(b-a)*k
def hand_(z,lean):a=np.linspace(0,np.pi,40);return tube(np.stack([.42*np.cos(a),.42+.78*np.sin(a),z+lean*np.sin(a)],1),.042)
B=dict(w=300,h=300,ext=2.5,cen=(0,.22,0),yaw=0,pitch=20)
o['bagB']=shot([(panel(-.30),'must','bone'),(hand_(-.30,-.10),'oak','x'),(T(box(1.72,.06,.56),0,-.48,0),'dark','x')],**B)
sb=lambda w,x,y,z:T(tm.creation.box((w,.022,.03)),x,y,z);st=join([sb(.055,-.84+i*.093,.40,.385) for i in range(19)]+[sb(.055,-.74+i*.093,-.42,.40) for i in range(17)])
o['bagF']=shot([(panel(.30),'must','bone'),(hand_(.34,.26),'oak','x'),(st,'white','x'),(T(lathe([(.001,.06),(.10,.05),(.12,.0),(.001,-.02)],30),0,.06,.52),'brass','cartilage')],**B)
# breath bag
def pil():
    m=T(sph);v=np.asarray(m.vertices).copy();q=np.sign(v)*np.abs(v)**.55;v=q/np.abs(q).max()*np.array([.62,.80,.26]);v[:,2]*=1+.10*np.sin(v[:,0]*18+3*np.sin(v[:,1]*5));return tm.Trimesh(v,m.faces,process=False)
o['bb']=shot([(pil(),'foil','cartilage'),(T(lathe([(.13,-.10),(.13,.16),(.10,.18),(.10,-.10)],30,'y'),0,.86,0),'tab','cartilage'),(T(lathe([(.075,0),(.075,.46),(.055,.46),(.055,0)],30,'y'),0,1.0,0),'white','x')],w=200,h=290,ext=2.55,cen=(0,.30,0))
# machine
def gear(a,n=10,r=.20):
    p=[lathe([(.001,.05),(r,.05),(r,-.05),(.001,-.05)],40)];p+=[T(T(box(.085,.10,.09,r=.012),0,r+.03,0),R=rotz(a+i*360/n)) for i in range(n)];return join(p)
def mach(a):
    f=[(T(box(1.30,.92,.62,r=.16),0,-.06,0),'vio','cartilage'),(T(box(1.46,.16,.74,r=.06),0,-.56,0),'navy','cartilage')]
    f.append((T(lathe([(.16,.0),(.18,.12),(.34,.36),(.30,.36),(.14,.10)],40,'y'),-.36,.36,0),'brass','cartilage'))
    f.append((T(lathe([(.30,.10),(.40,.10),(.42,.04),(.42,-.06),(.30,-.06)],50),-.14,-.08,.32),'brass','cartilage'));f.append((T(lathe([(.001,.0),(.31,.0),(.31,-.02),(.001,-.02)],40),-.14,-.08,.34),'dark','x'))
    f.append((T(gear(a),.44,.06,.36),'org','bone'));f.append((T(gear(-a*10/7+12,7,.13),.44,-.26,.36),'white','bone'))
    f.append((T(lathe([(.10,.0),(.10,.10),(.07,.14),(.001,.15)],30,'y'),.30,.40,0),'dark','cartilage'))
    f.append((join([T(sph,x,y,.31,s=(.03,.03,.02)) for x in(-.58,.58) for y in(-.42,.30)]),'brass','cartilage'));return f
o['mac']=[shot(mach(a),w=170,h=150,ext=1.75,cen=(0,.02,0),yaw=-12,pitch=12) for a in np.arange(6)*6.]
d=o['mac'][0];o['mpt']=dict(port=tuple(float(v) for v in d['pix'](np.array((-.14,-.08,.36)))),lamp=tuple(float(v) for v in d['pix'](np.array((.30,.50,.0)))),r=float(.31*d['view']['s']))
def L(d):return [L(q) for q in d] if isinstance(d,list) else ({k:v for k,v in d.items() if k not in('pix','pid')} if isinstance(d,dict) else d)
pickle.dump({k:L(v) for k,v in o.items()},open(OUT+'a/prop.pkl','wb'));print(o['mpt'])
show([o['tab'][0],o['tab'][2],o['ibu'],o['bagB'],o['bagF'],o['bb'],o['mac'][0],o['mac'][3]],OUT+'t/p.png',bg=(120,90,110),k=1)
