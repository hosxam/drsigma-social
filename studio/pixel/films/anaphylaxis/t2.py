from geo import *
from facep import paint
OPEN=({1:(10,-5,5),2:(12,16,8),3:(14,18,10),4:(18,20,12),5:(20,20,12)},{1:-30,2:3,3:1,4:-1,5:-3})
PIN=({1:(10,10,25),2:(48,42,22),3:(46,48,28),4:(50,54,30),5:(50,56,30)},{1:-45,2:3,3:1,4:-1,5:-3})
CL=({1:(0,2,10),2:(20,28,16),3:(22,30,18),4:(24,32,18),5:(26,32,18)},{1:-8,2:4,3:1,4:-3,5:-7})
KY=[(PIN,(.098,.603,.125),(-.7,.6,-.1),(-.3,-.5,.6)),(OPEN,(.112,.585,.125),(-.75,.5,-.15),(-.3,-.5,.6)),(CL,(.094,.607,.112),(-.95,.20,-.10),(.05,.18,.95))]
def scene(k,df=None,aon=10):
    i=min(1,int(k));q=k-i;A,B=KY[i],KY[i+1];lp=lambda a,b:tuple(np.array(a)*(1-q)+np.array(b)*q);m,I=hand(*mixp(A[0],B[0],q));wr,u,dd=lp(A[1],B[1]),lp(A[2],B[2]),lp(A[3],B[3]);p,f=place(m,I,wr,u,dd);h=write('h_t',p);s,_=place(sleeve(m,I,0),I,wr,u,dd);sl=write('s_t',s)
    d=sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape),(h,'.','skin','skin'),(sl,'.',TU,'skin')],300,520,ext=.43,cen=(0.0,.675,0),yaw=8,pitch=0,aon=aon,deform=df or (lambda v,n:hijab(v,n)));d['names'][2:]=['tunic','hand','sleeve'];fix(d);d['pinch']=d['pix']((f(I['jp'][1][3])+f(I['jp'][2][3]))/2);return d
if __name__=='__main__':
    R=[]
    for k,kw in((0,{}),(1,dict(o=1.15,worry=1)),(2,dict(o=1.2,worry=1,flush=.8,hive=.6,sw=.6))):
        a=scene(k,aon=8);a['im']=paint(a['im'],a['P'],a['face'],**kw);R.append(a);print(a['pinch'])
    show(R,'/tmp/an/t1.png',k=2)
