from collections import Counter,defaultdict
from math import comb,sqrt
from itertools import combinations
import csv
eras=defaultdict(list)
for row in list(csv.reader(open('outputs/history/draws.csv')))[1:]:
 eras[tuple(map(int,row[7:9]))].append((row[0],tuple(map(int,row[1:6])),int(row[6])))
hist=defaultdict(list);full=Counter();events=defaultdict(list)
for (w,r),group in eras.items():
 for i,(date,a,b) in enumerate(group):
  hist[a].append((date,b));full[a,b]+=1
  C=comb(w,5)
  events['neighbors'].append((any(y==x+1 for x,y in zip(a,a[1:])),1-comb(w-4,5)/C))
  events['double'].append((b in a,5/w))
  events['birthday'].append((max(a)<=31,comb(31,5)/C))
  if i:
   _,prev,red=group[i-1]
   events['repeat'].append((bool(set(a)&set(prev)),1-comb(w-5,5)/C))
   events['red'].append((red==b,1/r))
print([x for x in hist.items() if len(x[1])>1], max(full.values()))
for key,arr in events.items():
 n=sum(v for v,p in arr);m=sum(p for v,p in arr);sd=sqrt(sum(p*(1-p) for v,p in arr))
 print(key,len(arr),n,round(m,2),round(sd,2),round((n-m)/sd,2))
