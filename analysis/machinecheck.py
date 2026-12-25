import csv,collections as c,datetime as dt
results={a[0]:list(map(int,a[1:9])) for a in list(csv.reader(open('outputs/history/draws.csv')))[1:] if '2005-08-31'<=a[0]<='2026-12-21'}
rec=[]
for a in csv.reader(open('work/records.tsv'),delimiter='\t'):
 if len(a)==13:a.insert(10,'')
 page,date,*z=a
 try:date=str(dt.datetime.strptime(date,'%m/%d/%y').date())
 except:print('date',date)
 nums=list(map(int,z[:8]+z[9:11]))
 label=''.join(z[11:])
 typ='draw' if label.startswith('Draw') else 'pre' if label.startswith('Pre') else 'post'
 rec.append([date,typ,*nums,z[8],page,label])
by=c.defaultdict(list)
for a in rec:by[a[0]].append(a)
def match(a):return a[0] in results and sorted(a[2:7])+[a[9]]==results[a[0]][:6]
def valid(a):
 return a[0] in results and len(set(a[2:7]))==5 and min(a[2:7])>0 and max(a[2:7])<=results[a[0]][6] and 1<=a[9]<=results[a[0]][7]
def ids(a):return tuple(a[7:9]+a[10:12])
if __name__=='__main__':
 print(len(results),len(by),c.Counter(a[1] for a in rec))
 print('extra',set(by)-set(results),'missing',set(results)-set(by))
 print('mismatch',[a[:2] for a in rec if a[1]=='draw' and not match(a)])
 print('invalid',[(a[0],a[1]) for a in rec if a[0] in results and not valid(a)])
 print('groups',c.Counter(tuple(c.Counter(a[1] for a in g).items()) for g in by.values()).most_common(12))
 print('post',c.Counter(tuple(c.Counter(a[1] for a in g).items()) for d,g in by.items() if d>='2020-09-30'))
 print('postdraw',[(d,ids(g[-1])) for d,g in by.items() if d>='2020-09-30' and not(13<=g[-1][7]<=16 and 42<=g[-1][8]<=47 and 13<=g[-1][10]<=16 and 27<=g[-1][11]<=32)][:30])
 print('mixed',sum(len(set(map(ids,g)))>1 for d,g in by.items() if d>='2020-09-30'))
