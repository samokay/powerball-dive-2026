import csv,datetime as dt,collections as c
from pathlib import Path
rows=[row for row in csv.reader(open('outputs/history/draws.csv')) if row[7:9]==['69','26']]
expected=[d.isoformat() for i in range(5000) if (d:=dt.date(2015,10,7)+dt.timedelta(days=i))<=dt.date(2026,12,23) and (d.weekday() in [2,5] or d.weekday()==0 and d>=dt.date(2021,8,23))]
assert [a[0] for a in rows]==expected
old=[a for a in rows if a[0]<'2020-09-30']
new=rows[len(old):];half=len(new)//2
groups=[old,new[:half],new[half:]]
for g in groups:print(g[0][0],g[-1][0],len(g))
with open('work/input.txt','w') as f:
 print(len(old),half,len(new)-half,file=f)
 for a in rows:print(*a[1:7],file=f)
with open('work/by_num.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['color','number','pre','post_early','post_late','post_total'])
 for color,sel,m in [('white',slice(1,6),69),('red',slice(6,7),26)]:
  oldct,first,last=[c.Counter(int(x) for a in g for x in a[sel]) for g in groups]
  for v in range(1,m+1):wr.writerow([color,v,oldct[v],first[v],last[v],first[v]+last[v]])
  print(color,(first+last).most_common(4),first.most_common(6),[last[x] for x,n in first.most_common(6)])
