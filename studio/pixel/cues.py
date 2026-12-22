import json,re,sys,soundfile as sf
def words(f):return [(re.sub(r'[^a-z0-9%]','',a.lower()),s,e) for a,s,e in json.load(open(f))]
def find(W,ph,n=0):
    p=ph.split();h=[i for i in range(len(W)-len(p)+1) if [w[0] for w in W[i:i+len(p)]]==p]
    assert len(h)>n,(ph,n,len(h));return W[h[n]][1]
def go(name,spec,tail):
    W=words(f'/home/claude/tts/vo_{name}.json');c={}
    for k,(ph,n,off) in spec.items():c[k]=round(find(W,ph,n)+off,3)
    d=round(W[-1][2]+tail,3);json.dump(dict(c=c,dur=d),open(f'q_{name}.json','w'));print(d,c);return W
if __name__=='__main__':
    if sys.argv[1]=='flat':
        W=go('flat',dict(why=('so why',0,-.08),film=('in films',0,-.12),x=('but look',0,-.55),look=('but look',0,-.05),node=('with one',0,-.1),fires=('it fires',0,-.02),vf=('sometimes that',0,-.05),pump0=('the heart shakes',0,-.05),thatvf=('thats vf',0,-.05),shock=('a shock',0,-.08),silence=('and in',0,.1),again=('take over',0,-.35),but=('but a',0,-.08),nothing=('nothing is',0,-.05),wont=('so a',0,-.05),hands=('hands',0,-.10),become=('and you',0,-.05),adr=('then adrenaline',0,-.08),every=('and every',0,-.08),check=('check the',0,-.05),shakes=('now its',0,-.05),now=('now you',0,-.06),chaos=('shock it',0,-.75),quiet=('silence',1,-.05),end=('push',2,.62)),1.0)
    if sys.argv[1]=='co':
        W=words('/home/claude/tts/vo_co.json')
        go('co',dict(why=('so why',0,-.06),look=('look at',0,-.08),full=('that look',0,-.05),what=('but full',0,-.05),cant=('it cant',0,-.05),lets=('so lets',0,-.08),seats=('has seats',0,.45),heat=('now the',0,-.08),mono=('carbon monoxide',0,-.06),takes=('it takes',0,-.0),go=('and it',0,.1),blood=('so the',0,-.08),cells=('but his',0,-.06),trust=('so dont',0,-.08),test=('test the',0,-.08),pure=('and give',0,-.0),room=('on room',0,-.05),ninety=('on pure',0,.0),ask=('then ask',0,-.08),anyone=('does anyone',0,-.05),last=('96%',1,-.10),true=('this time',0,-.05)),1.0)
