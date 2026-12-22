from organ import *
import time;t=time.time()
T=(.008,.4877,.03)
A={}
A['lungs']=lambda:sprite([('lung','(?i)(lobe|segment|lung|lingul)','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],cen=(.005,.51,.0),ext=.32,w=270,h=300)
A['belly']=lambda:sprite([('colon','(?<!appendix)$','colon','haustra'),('sbowel','jejunum|ileum','gut','tube'),('liver','lobe|seg','liver','lobe'),('colon','appendix','inflamed','wet')],cen=(.005,.20,.03),ext=.50,w=270,h=420)
A['colon_app']=lambda:sprite([('colon','caecum|ascending|ileocecal','colon','haustra'),('sbowel','ileum_terminal','gut','tube'),('colon','appendix','inflamed','wet')],cen=(-.075,.12,.03),ext=.20,w=270,h=420)
A['brain_side']=lambda:sprite([('brain','.','brain','brain')],cen=(0,.835,0),ext=.17,yaw=90,pitch=0,w=270,h=210,aol=.012)
A['brain_front']=lambda:sprite([('brain','.','brain','brain')],cen=(0,.835,0),ext=.17,yaw=0,pitch=0,w=230,h=210,aol=.012)
A['eye']=lambda:sprite([('eye','(?i)sclera|cornea|iris','sclera','smooth')],cen=(.032,.81,.085),ext=.034,yaw=60,pitch=0,w=270,h=270,aol=.006)
HR=hx('08060a 0c090d 120e14 18131a 201a22 2a232c 362e38 463c48 584c5a 6e6070 8a7c8c')
HJ=hx('0c1a2c 122840 1a3854 244c6c 306284 40789a 5690b0 74a8c4 98c2d6 c0dce8 e6f4fa')
MAN=[('skinm','.','skin','skin'),('hair','.',HR,'x'),('brow','.',HR,'x')]
WOMAN=[('skinf','.','skin','skin'),('hijab','.',HJ,'smooth'),('browf','.',HR,'x')]
A['man']=lambda:sprite(MAN,cen=(0,.55,0),ext=.85,yaw=-12,pitch=0,w=270,h=420,aol=.08)
for _y,_n in((60,'r'),(0,'f'),(-60,'l')):
    A['headm_'+_n]=lambda _y=_y:sprite(MAN,cen=(0,.80,0),ext=.30,yaw=_y,pitch=0,w=270,h=300,aol=.03)
    A['headf_'+_n]=lambda _y=_y:sprite(WOMAN,cen=(0,.76,-.03),ext=.30,yaw=_y,pitch=0,w=270,h=300,aol=.03)
if __name__=='__main__':
    for k in(sys.argv[1:] or A):
        try:d=A[k]();save(k,d);print(k,round(time.time()-t,1),d['m'].mean().round(2),len(d['names']),flush=True)
        except Exception as e:print(k,repr(e)[:200])
