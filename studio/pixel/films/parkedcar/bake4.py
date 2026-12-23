import sys;sys.path.insert(0,'/home/claude/px/vid/quietmanager')
import bgeo as G,pickle
G.thyroid();d=G.sprite([('thy','.',G.THY,'lobe'),('tve','.','vein','x'),('tar','.','artery','x')],**G.CAM(sc=1500.,w=150,h=150,aon=20))
pickle.dump(dict(im=d['im'],m=d['m']),open('/home/claude/px/vid/parkedcar/a/thy.pkl','wb'));print(d['m'].sum())
