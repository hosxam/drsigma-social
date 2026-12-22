from sec import Eye
L=lambda a,b,k:a+(b-a)*k
ST={}
for k in range(9):u=k/8;ST['A%d'%k]=Eye(L(1.5,2.9,u),2.9,L(.42,.62,u),u**1.3)
ST['A9']=Eye(2.95,2.9,.68,1.22);ST['A10']=Eye(3.0,2.9,.74,1.45)
for k in range(3):ST['H%d'%k]=Eye(2.9,2.9,.62,1.,(k+1)/3)
for k in range(7):u=(k+1)/7;ST['R%d'%k]=Eye(L(2.9,1.7,u),2.9,L(.62,.08,u),(1-u)**1.3,1.)
for k in range(8):u=k/7;ST['D%d'%k]=Eye(L(1.7,2.9,u),2.9,L(.08,.10,u),.14*u,1.)
ST['N']=Eye(1.5,3.5,.05)
