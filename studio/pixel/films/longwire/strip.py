import sys,time,importlib.util,os
os.chdir('/home/claude/px');sys.path[:0]=['/home/claude/px','/home/claude/px/vid/longwire']
sp=importlib.util.spec_from_file_location('lwfilm','/home/claude/px/vid/longwire/film.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
import numpy as np,cv2
def go(ts,o,n=7):
    r=[]
    for t in ts:
        a=time.time();r.append(F.frame(t));print(t,round((time.time()-a)*1000),end=' ')
    r+=[r[0]*0]*(-len(r)%n);r=[np.concatenate(r[i:i+n],1) for i in range(0,len(r),n)];cv2.imwrite('/home/claude/px/vid/longwire/t/'+o,np.concatenate(r,0)[...,::-1])
if __name__=='__main__':
    if len(sys.argv)>2:go([float(x) for x in sys.argv[2:]],sys.argv[1],6)
    else:
        go([5.4,7.2,8.4,8.95,9.15,9.9,11.2,12.0,12.8,13.4,14.2,14.7,15.4,16.2],'s1.png')
        go([17.0,18.2,19.1,20.2,21.1,21.9,22.8,23.2,23.8,24.6,25.2,25.9,26.8,27.6],'s2.png')
        go([28.5,29.6,30.5,31.2,32.0,32.9,33.8,34.9,35.8,36.1,36.8,37.6,38.5,40.4],'s3.png')
