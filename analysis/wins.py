import csv,collections as c,statistics as st
draws=list(csv.DictReader(open('outputs/history/draws.csv')))
raw=list(csv.DictReader(open('work/history_raw.csv')))
assert [a['date'] for a in raw]==[a['date'] for a in draws]
data=[]
for a,b in zip(draws,raw):
 data.append((a['date'],a['white_pool']+'/'+a['red_pool'],int(b['match_5_bonus_winners']),int(b['jackpot_usd'] or 0),int(b['cash_value_usd'] or 0)))
print('blank',sum(not b['match_5_bonus_winners'] for b in raw),'missing prize',sum(not x[3] for x in data))
print([a for a in data if a[0] in ('1993-04-03','2000-12-27')])
wins=[x for x in data if x[2]]
for k in ['all',*dict.fromkeys(x[1] for x in data)]:
 a=[x for x in data if k=='all' or k==x[1]];b=[x for x in a if x[2]]
 print(k,len(a),len(b),sum(x[2] for x in b),len(b)/len(a),st.median(x[3] for x in b),max(b,key=lambda x:x[3]),c.Counter(x[2] for x in b))
print('bad resets',[(x[:4],y[:4]) for x,y in zip(data,data[1:]) if y[3]<x[3]*.8 and not x[2]][:6])
print('high',sorted(wins,key=lambda x:-x[3])[:4])
print('runs',sorted([(data.index(y)-data.index(x)-1,x[0],y[0]) for x,y in zip(wins,wins[1:])],reverse=True)[:4])
print('recent',wins[-3:])
