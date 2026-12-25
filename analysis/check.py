import csv,datetime as dt,collections as c
def read(file):
 return list(csv.reader(open(file)))[1:]
early={a[0]:list(map(int,a[1:7])) for a in read('work/early.csv')}
ny={a[0][:10]:list(map(int,a[1].split())) for a in read('work/draws.csv')}
raw={a[1]:list(map(int,a[2].split()+[a[3]])) for a in read('work/history_raw.csv') if a[2]}
for x,y in [(early,raw),(ny,raw),(ny,early)]:
 diff=[(v,x[v],y[v]) for v in sorted(x.keys()&y.keys()) if x[v]!=y[v]]
 print(len(x.keys()&y.keys()),len(diff),diff[:3])
starts=['1992-04-22','1997-11-05','2002-10-09','2005-08-31','2009-01-07','2012-01-18','2015-10-07','2026-12-24']
pools=[(45,45),(49,42),(53,42),(55,42),(59,39),(59,35),(69,26)]
D=early|raw
for a,b,(w,r) in zip(starts,starts[1:],pools):
 rows=[(v,x) for v,x in sorted(D.items()) if a<=v<b]
 print(a,len(rows),[(v,x) for v,x in rows if len(set(x[:5]))!=5 or min(x)<1 or max(x[:5])>w or x[5]>r][:5])
