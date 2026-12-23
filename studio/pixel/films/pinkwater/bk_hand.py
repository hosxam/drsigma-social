from hands import *
import hands as HN
HN.SLV[:]=hx('04180e 082a18 0e4024 185a34 267446 3a8e5a 56a874 7cc094 a6d6b6 cfeada f2fbf5')
HN.BRN=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff');HN.NWID=.0
o=[HN.shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=420,h=380,ext=2.85,cen=(.35,.0,0),aon=12) for q in np.linspace(0,1,4)]
pickle.dump(o,open(HERE+'a/hand.pkl','wb'));show(o,HERE+'t/h.png',bg=(20,40,48),k=1)
