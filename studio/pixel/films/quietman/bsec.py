from sec import *
o=dict(L=paint(*LV,20,0),Q=[paint(*QV,11,k) for k in np.linspace(-1,1,17)])
for d in [o['L']]+o['Q']:d.pop('U'),d.pop('V')
pickle.dump(o,open('/home/claude/px/vid/quietman/a/sec.pkl','wb'))
