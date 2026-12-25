import csv,datetime,collections
D=datetime.date.fromisoformat
early={}
for r in csv.DictReader(open('work/early.csv')):
 try: early[r['drawdate']]=tuple(int(r[k]) for k in ['ball1','ball2','ball3','ball4','ball5','powerball'])
 except: print('bad early',r)
raw={}
for r in csv.DictReader(open('work/history_raw.csv')):
 try: raw[r['date']]=tuple(map(int,r['white_balls'].split()))+(int(r['bonus_ball']),)
 except: pass
ny={}
for r in csv.DictReader(open('work/draws.csv')):
 ny[r['draw_date'][:10]]=tuple(map(int,r['winning_numbers'].split()))
def dif(a,b):
 return [(k,a[k],b[k]) for k in sorted(a.keys()&b.keys()) if sorted(a[k][:5])!=sorted(b[k][:5]) or a[k][5]!=b[k][5]]
print('early/raw conflicts',len(dif(early,raw)),dif(early,raw)[:8])
print('raw/ny conflicts',len(dif(raw,ny)),dif(raw,ny)[:8])
merged=early|raw|ny
with open('work/history.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['date','ball1','ball2','ball3','ball4','ball5','powerball'])
 for k,v in sorted(merged.items()):w.writerow([k,*v])
print('merged',len(merged),min(merged),max(merged))
missing=[]
d=D(min(merged)); end=D(max(merged))
while d<=end:
 if (d.weekday() in (2,5) or d>=D('2021-08-23') and d.weekday()==0) and str(d) not in merged:missing.append(str(d))
 d+=datetime.timedelta(days=1)
print('missing',len(missing),missing[:100])
print('off schedule',[(k,D(k).strftime('%a')) for k in sorted(merged) if D(k).weekday() not in ((0,2,5) if D(k)>=D('2021-08-23') else (2,5))][:100])
