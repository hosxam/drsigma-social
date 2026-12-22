# queue.py : builds lessons/<folder>/post.json for every ready video and lessons/queue.json (dates). Safe to rerun; dated entries never move.
import csv,json,os,re,datetime as D
os.chdir('/home/claude/drsigma-social')
RAW='https://raw.githubusercontent.com/hosxam/drsigma-social/main/lessons/'
T=json.load(open('lessons/plan/titles.json'))
rows=list(csv.DictReader(open('lessons/index.csv')))
Q=json.load(open('lessons/queue.json')) if os.path.exists('lessons/queue.json') else []
have={q['folder'] for q in Q}
for r in rows:
    d=r['folder'];c=open(f'lessons/{d}/caption.txt').read().strip()
    tags=re.findall(r'#(\w+)',c.split('\n')[-1]);assert 3<=len(tags)<=5,d
    body=[p for p in c.split('\n\n') if not p.startswith(('Now try','Send this','Anatomy models','#','Hand model','Foot model'))]
    cred=[p for p in c.split('\n\n') if re.match(r'(Anatomy|Hand|Foot).*model',p)]
    t=T.get(r['no'],r['question'])+' #EMREE';assert len(t)<=100,t
    yt='\n\n'.join(body+['DrSigma is EMREE exam prep for doctors applying to residency in the UAE: https://drsigma.net','Animation made with AI tools. '+' '.join(cred),' '.join('#'+x for x in tags)+' #Shorts'])
    j=dict(no=int(r['no']),video=RAW+d+'/video.mp4',cover=RAW+d+'/cover.jpg',caption=c,youtube_title=t,youtube_text=yt,youtube_tags=['EMREE','EMREE exam','UAE residency','EMREE 2027']+[x for x in tags if x!='EMREE'])
    assert '—' not in c+yt; json.dump(j,open(f'lessons/{d}/post.json','w'),ensure_ascii=False,indent=1)
order=json.load(open('lessons/plan/order.json')) if os.path.exists('lessons/plan/order.json') else []
new=sorted([r['folder'] for r in rows if r['folder'] not in have],key=lambda f:(order.index(int(f[:3])) if int(f[:3]) in order else 999,f))
last=max([q['at'] for q in Q if q['at']>'2026-12-22T19']+['2026-12-22T18:00'])
t=D.datetime.fromisoformat(last[:16])
SKIP={'2027-01-11T10:00','2027-01-14T10:00'}   # kept: enrolment opens, results day
step=lambda t:t+D.timedelta(hours=8) if t.hour==10 else (t+D.timedelta(days=1)).replace(hour=10)
for f in new:
    t=step(t)
    while t.strftime('%Y-%m-%dT%H:%M') in SKIP: t=step(t)
    Q.append(dict(at=t.strftime('%Y-%m-%dT%H:%M:00+04:00'),folder=f))
json.dump(Q,open('lessons/queue.json','w'),indent=0)
for q in Q: print(q['at'][:16],q['folder'])
