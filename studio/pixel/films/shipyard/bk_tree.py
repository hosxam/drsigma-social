import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/shipyard/';c=dict(cen=(.004,.500,.0),ext=.40,w=300,h=440,yaw=-6,pitch=3);nn=[n for n in names('lung') if re.search('(?i)bronch',n) and not re.search('(?i)segment',n)];print(len(names('lung')),len(nn),nn[:4])
t=sprite([('lung','(?i)^(?!.*segment).*bronch','cart','tube'),('bronchus','.','cart','tube'),('trachea','.','cart','cartilage')],aon=18,aol=.02,**c)
o=pickle.load(open(D+'a/org.pkl','rb'));o['tree']={k:t[k] for k in('im','m')};pickle.dump(o,open(D+'a/org.pkl','wb'));show([t],D+'t/tree.png',(20,40,50),1)
