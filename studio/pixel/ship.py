# ship.py no:name:slug ... : copy finished films into the repo, update index + plan
import json,csv,shutil,subprocess,os,sys
os.chdir('/home/claude/drsigma-social')
P='lessons/plan/videos.json';v=json.load(open(P));by={x['no']:x for x in v}
rows=list(csv.reader(open('lessons/index.csv')));head,rows=rows[0],rows[1:]
for a in sys.argv[1:]:
    no,n,s=a.split(':');no=int(no);x=by[no];src=f'/home/claude/px/vid/{n}/'
    L=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src+'video.mp4']))
    c=open(src+'caption.txt').read();assert '—' not in c and '–' not in c,n
    d=f'{no:03d}-{s}';os.makedirs('lessons/'+d,exist_ok=True)
    for f in('video.mp4','cover.jpg','caption.txt'): shutil.copy(src+f,f'lessons/{d}/{f}')
    rows=[r for r in rows if r[0]!=str(no)]
    rows.append([no,d,x['hook'],x['t'],x['slot'].rsplit(' ',1)[0],x['slot'],round(L),'ready','']);x['status']='Done'
    F=f'studio/pixel/films/{n}';os.makedirs(F,exist_ok=True)
    for f in os.listdir(src):
        if f.endswith('.py'): shutil.copy(src+f,F)
    for e in('wav','json'): shutil.copy(f'/home/claude/tts/vo_{n}.{e}',F)
    print(no,x['hook'],round(L))
rows.sort(key=lambda r:int(r[0]))
f=open('lessons/index.csv','w',newline='');w=csv.writer(f,lineterminator='\n');w.writerow(head);w.writerows(rows);f.close()
json.dump(v,open(P,'w'),ensure_ascii=False,indent=0)
