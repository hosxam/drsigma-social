from bk_sdf import *
def villi():
    s=S();r=np.random.default_rng(7);g=0
    for ring,(R0,z,n,L) in enumerate(((3.9,-2.6,20,1.5),(4.7,-1.2,20,1.9),(5.7,.4,20,2.2))):
        for i in range(n):
            a=2*np.pi*(i+.5*(ring%2)+r.uniform(-.2,.2))/n;b=np.array([1.22*R0*np.cos(a)*.86,1.75*R0*np.sin(a)*.86,z]);d=-np.array([np.cos(a),np.sin(a),-.25]);l=L*r.uniform(.8,1.15);w=r.uniform(.34,.44)
            m=b+d*l*.5+r.uniform(-.12,.12,3);e=b+d*l;g+=1;s.chain([b-d*2.0,m,e],[w*1.15,w,w*.82],1,g,.1)
    o=s.render(300,520,0,0,34,5,.9);n1=noise(520,300,.9,4);P=o['P'];fade=np.clip((P[...,2]+3.4)/4.6,.18,1);tint=.03*n1+.05*np.sin(P[...,1]*15+P[...,0]*9)-.42*(1-fade)
    im,m=shade(o,{1:(hx('1e0614 3a0c20 5c162e 80243a a43a48 c4565a dc7a72 ee9e90 f8c2b2 fee2d6 ffffff'),.4,1.)},dz=.85,edge=.2,tint=tint,rim=.3,ol=(18,2,14));return pk(im,m)
if __name__=='__main__':p=villi();dump('gut',p);sh([p],'gut',1.5,(40,8,26))
