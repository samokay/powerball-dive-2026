from machinecheck import *
import itertools
from pathlib import Path
base=Path('outputs')
reasons={}
for date in sorted(set(by)|set(results)):
 g=by.get(date,[])
 issues=[]
 if date not in results:issues.append('unrecognized or off-schedule date')
 if not g:issues.append('missing date in PDF')
 else:
  if [a[1] for a in g] not in [['pre']*4+['draw'],['pre']*4+['draw','post']]:issues.append('unexpected row count or order')
  if any(a[1]=='draw' and not match(a) for a in g):issues.append('draw not matched')
  if date in results and any(not valid(a) for a in g):issues.append('out-of-range or duplicate ball')
  if len(set(map(ids,g)))!=1:issues.append('IDs vary within date')
  if date in results and date>='2020-09-30' and any(a[7] not in range(13,17) or a[10] not in range(13,17) or a[8] not in range(42,48) or a[11] not in range(27,33) for a in g):issues.append('atypical ID')
 reasons[date]=' | '.join(issues)
clean=[d for d in results if d>='2020-09-30' and not reasons[d]]
print(len(clean),len([d for d in results if d>='2020-09-30']))
print([c.Counter(by[d][-1][j] for d in clean) for j in [7,8,10,11]])
print('matched dates',len(set(a[0] for a in rec if a[1]=='draw' and match(a))))
print('first/last',clean[0],clean[-1])
with open(base/'powerball-machine-log.csv','w') as f,open('work/matrix.txt','w') as data:
 wr=csv.writer(f)
 wr.writerow(['date_as_parsed','stage','white_1','white_2','white_3','white_4','white_5','white_machine','white_set','red_ball','red_machine','red_set','power_play_raw','pdf_page','source_label','date_flags','in_analysis'])
 for a in rec:wr.writerow(a+[reasons[a[0]],int(a[0] in clean)])
 for d in clean:
  g=by[d]
  print(d[:4],*ids(g[-1]),*[v for a in g for v in a[2:7]+[a[9]]],file=data)
with open(base/'machine-date-checks.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['date_as_parsed','scheduled','pre','draw','post','matched_prize_draw','date_flags','in_analysis'])
 for date,flag in reasons.items():
  group=by.get(date,[])
  wr.writerow([date,int(date in results),*[sum(a[1]==mode for a in group) for mode in ['pre','draw','post']],int(any(match(a) for a in group if a[1]=='draw')),flag,int(date in clean)])
