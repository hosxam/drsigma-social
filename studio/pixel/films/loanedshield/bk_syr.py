from bk_micro import *
F=[.95-.87*i/7 for i in range(8)];SI=hx('1c2a4c 3a5484 6484b8 92b0da bcd4f0 e0eefc ffffff')
O=dict(g=[syr(GOLDA,28,f,sc=62) for f in F],s=[syr(SI,152,f,sc=62) for f in F],gs=[syr(GOLDA,24,f,sc=33,w=160,h=120) for f in F],ss=[syr(SI,156,f,sc=33,w=160,h=120) for f in F],gu=syr(GOLDA,-90,.95,True,40,70,250),su=syr(SI,-90,.95,True,40,70,250))
pickle.dump(O,open(AD+'syr.pkl','wb'));show([O['g'][0],O['g'][5],O['s'][3],O['gs'][0],O['ss'][7],O['gu'],O['su']],D+'w/sy.png',1)
