from pset import *
cam=camera(-28,14,38,(0,-.2,0));d=render(car(PC['sand'],0,0,0,0),cam,w=176,h=104,aon=16,aol=.5,edge=.05,pls=PLS);o=lit(d,cam);pickle.dump(dict(im=o['im'],m=o['m']),open(A_+'bcar.pkl','wb'))
