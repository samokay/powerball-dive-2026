from check import *
from PIL import Image,ImageDraw,ImageFont,ImageColor
from functools import lru_cache
import itertools as it,math,zipfile
from pathlib import Path
out=Path('outputs/history');out.mkdir(exist_ok=True)
rows=read('work/history.csv')
assert len(rows)==len(set(a[0] for a in rows))==3898
assert [v[0] for v in rows]==[str(d) for i in range(13000) if (d:=dt.date(1992,4,22)+dt.timedelta(days=i))<=dt.date(2026,12,23) and (d.weekday() in [2,5] or d.weekday()==0 and str(d)>='2021-08-23')]
era=[]
with open(out/'draws.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['date','white1','white2','white3','white4','white5','powerball','white_pool','red_pool','source'])
 for a,b,(w,r) in zip(starts,starts[1:],pools):
  E=[(v,list(map(int,z[:5])),int(z[5])) for v,*z in rows if a<=v<b]
  for date,A,B in E:
   assert sorted(set(A))==A and len(A)==5 and 1<=min(A)<=max(A)<=w and 1<=B<=r
   assert A+[B]==D[date]
   writer.writerow([date,*A,B,w,r,'NY' if date in ny else 'TB' if date in raw else 'JT'])
  era.append(E)
ink='#0c1929'; white='#fff8e8'; lime='#d8ff51'; red='#ff7766'; cyan='#6be3ef'; grey='#b2c5d6'; dim='#33475c'
@lru_cache(None)
def F(s,i):return ImageFont.truetype('/System/Library/Fonts/Avenir Next Condensed.ttc',s,index=i)
def t(x,y,v,s=32,color=white,anc='lm',width=1090,i=0):
 v=str(v)
 while d.textlength(v,font=F(s,i))>width:s-=1
 d.text((x,y),v,font=F(s,i),anchor=anc,fill=color)
def line(x,y,X,Y,color=dim,z=2):d.line((x,y,X,Y),color,z)
def dot(x,y,r,col):d.ellipse((x-r,y-r,x+r,y+r),col)
def mix(a,b,u):return tuple(round(i+(j-i)*u) for i,j in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
def start(n,title,deck):
 global im,d,num
 num=n;im=Image.new('RGB',(1200,1500),ink);d=ImageDraw.Draw(im)
 t(56,54,'POWERBALL    /    1992–2026                  3,898 DRAWS',29,lime)
 t(1144,54,f'{n:02}   /   19',29,lime,'rm')
 line(56,96,1144,96)
 t(53,173,title,96,white,'lm',1088,8)
 t(56,264,deck,39,white,'lm',1088,5)
def save(name,foot):
 t(56,1369,foot,32,grey,'lm',1088,5)
 line(56,1414,1144,1414)
 t(56,1458,'MAIN DRAWINGS    /    22 APR 1992 – 23 DEC 2026',26)
 t(1144,1458,'JT2002   /   TBEASON   /   NY LOTTERY',25,grey,'rm')
 path=out/f'{num:02}-{name}.png';im.save(path);files.append(path)
 sheet.paste(im.resize((300,375)),((num-1)%4*310,(num-1)//4*385))
def bands():
 for j,(E,(w,r)) in enumerate(zip(era,pools)):
  y=404+j*140
  line(56,y-68,1144,y-68)
  t(56,y-23,E[0][0][:4]+'–'+E[-1][0][:4],36,white)
  t(56,y+21,f'{w}W  /  {r}R',28,grey)
  yield j,E,w,r,y
files=[];sheet=Image.new('RGB',(1230,1915),'#637184')
start(1,'ALL 3,898 DRAWINGS','The white pool grew from 45 to 69. The red pool shrank from 45 to 26.')
for j,E,w,r,y in bands():
 t(56,y+51,f'{len(E):,} draws',22,lime)
 for i,(_,A,B) in enumerate(E):
  x=244+i*889/len(E)
  for v in A:d.point((x,y+32-v*1.38),white)
  d.point((x,y+62-B*.67),red)
save('timeline','Each row runs from oldest to newest. Higher marks mean larger numbers.')
for n,col,title in [(2,cyan,'WHITE BALLS'),(3,red,'RED POWERBALLS')]:
 start(n,title+' BY ERA','Each row starts at 1. Brighter colors mean more hits relative to chance.')
 for j,E,w,r,y in bands():
  freq=c.Counter(v for _,A,B in E for v in (A if n==2 else [B]))
  size=w if n==2 else r
  expected=sum(freq.values())/size
  for v in range(1,size+1):
   x=243+(v-1)*12.05
   if v==1 or v%10==0:t(x+5,y-40,v,21,grey,'mm')
   d.rectangle((x,y-15,x+10,y+48),mix('#20344b',col,min(1,max(0,(freq[v]/expected-.4)/1.2))))
  t(1144,y+16,f'#{freq.most_common()[0][0]}',29,lime,'rm',58)
 save('white' if n==2 else 'red','Scale runs from 0.4× to 1.6× the era average, clipped at both ends. Right = one leader.')
start(4,'WHICH PAIRS CAME UP MOST?','The most frequent white-ball pairs within each format.')
for j,E,w,r,y in bands():
 P=c.Counter(p for _,A,B in E for p in it.combinations(A,2));m=max(P.values());ties=sorted(p for p in P if P[p]==m)
 t(250,y,'   /   '.join(f'{a} + {b}' for a,b in ties)+'',51,lime,'lm',670)
 t(1138,y,f'{m} draws',40,white,'rm')
 print('pair',j,len(ties),m)
save('pairs','Each drawing contains ten distinct white-ball pairs. Counts reset at every rule change.')
def bar(x,y,p,color=cyan,width=616):
 line(x,y,x+width,y,dim,34)
 if p:line(x,y,x+p*width,y,color,34)
for n,title,deck,func,name in [(5,'A NUMBER CAME BACK','How often did a white number repeat from the previous draw?',lambda a,b,B:bool(set(a)&set(b)),'repeat'),(6,'SIDE BY SIDE','How often did two white numbers sit next to each other, like 8 and 9?',lambda a,b,B:any(y==x+1 for x,y in zip(a,a[1:])),'neighbors'),(10,'THE BIRTHDAY TEST','How often did all five white numbers fit between 1 and 31?',lambda a,b,B:max(a)<=31,'birthday'),(11,'SAME NUMBER, TWO COLORS','How often did the red Powerball match one of the five white balls?',lambda a,b,B:B in a,'double')]:
 start(n,title,deck)
 for j,E,w,r,y in bands():
  flags=[func(a,E[i-1][1],B) for i,(_,a,B) in enumerate(E) if n!=5 or i]
  total=sum(flags);p=total/len(flags)
  exp={5:1-math.comb(w-5,5)/math.comb(w,5),6:1-math.comb(w-4,5)/math.comb(w,5),10:math.comb(31,5)/math.comb(w,5),11:5/w}[n]
  scale={5:.65,6:.5,10:.25,11:.2}[n]
  assert p<=scale
  bar(248,y,p/scale,red if n==11 else cyan)
  x=248+616*exp/scale;line(x,y-31,x,y+31,lime,6)
  t(1139,y-12,f'{p:.1%}',53,white,'rm')
  t(1139,y+33,f'{total} of {len(flags):,}',27,grey,'rm')
  if n==10:print(j,total,p)
 save(name,f'Bars run from 0 to {scale:.0%}. Lime ticks show the fair-draw probability.'+(' First draw per era excluded.' if n==5 else ''))
start(7,'FIVE NUMBERS ADDED UP','Larger pools pushed the typical white-ball total higher.')
for j,E,w,r,y in bands():
 sums=[sum(a) for _,a,B in E];bins=c.Counter(s//10 for s in sums)
 for v in range(35):
  x=248+v*21;h=800*bins[v]/len(E)
  if h:d.rectangle((x,y+45-h,x+17,y+45),cyan)
  if v%10==0:t(x,y+59,v*10,19,grey,'mm')
 x=248+3*(w+1)*21/10;line(x,y-57,x,y+45,lime,3)
 t(1140,y,f'{sum(sums)/len(E):.1f}',43,white,'rm')
save('totals','Bars group sums by tens, scaled by draw count. Lime = expected mean. Right = actual mean.')
start(8,'ODD OR EVEN?','The split of odd white balls in each drawing, from zero to five.')
colors=['#53728d','#659fca',cyan,lime,'#ffae66',red]
for j,E,w,r,y in bands():
 counts=c.Counter(sum(v%2 for v in a) for _,a,B in E);x=244
 for i in range(6):
  z=x+887*counts[i]/len(E);d.rectangle((x,y-36,z-1,y+36),colors[i])
  if z-x>66:t((x+z)/2,y,f'{counts[i]/len(E):.0%}',28,ink,'mm')
  x=z
for i in range(6):
 x=90+i*178;dot(x,1310,12,colors[i]);t(x+23,1310,f'{i} odd',28)
save('parity','Each strip represents 100% of the era’s drawings. Small segments are unlabeled.')
start(9,'THE LONGEST WAIT','Most draws skipped between two hits by the same white ball.')
for j,E,w,r,y in bands():
 last={};gaps=[]
 for i,(date,A,B) in enumerate(E):
  for v in A:
   if v in last:gaps.append((i-last[v]-1,v,E[last[v]][0],date))
   last[v]=i
 g,v,a,b=max(gaps);print('gap',g,v);assert g<=120
 dot(280,y,34,white);t(280,y,v,36,ink,'mm')
 t(340,y,a+'   /   '+b,30,white,'lm',318)
 bar(685,y,g/120,lime,330);t(1139,y,g,44,white,'rm')
save('gaps','Dates mark appearances. Each bar spans 0–120 draws. One example shown for ties.')
start(12,'HOW THE JACKPOT ODDS CHANGED','A single play was 5.3 times as likely to win the jackpot in 1992 as in 2026.')
for j,E,w,r,y in bands():
 odds=math.comb(w,5)*r
 bar(245,y-17,odds/300000000,lime if j==6 else cyan,880)
 t(245,y+34,f'1 in {odds:,}',34)
 t(1138,y+34,str(len(E))+ ' draws',28,grey,'rm')
save('odds','Bar length counts possible tickets, from 0 to 300 million. Five white balls plus one red.')
for j,(E,(w,r)) in enumerate(zip(era,pools)):
 start(13+j,f'{w} WHITE   /   {r} RED',f'{E[0][0]}   to   {E[-1][0]}                  {len(E):,} drawings')
 for k,(size,color,y0,h) in enumerate([(w,white,392,540),(r,red,1015,272)]):
  freq=c.Counter(v for _,A,B in E for v in ([B] if k else A))
  for v in range(1,size+1):
   y=y0+(size-v)*h/size
   if v%10==0 or v==1 or (v==size and size%10>2):t(101,y,v,22,grey,'rm')
   line(120,y,925,y,'#1b2c40',1)
   line(950,y,950+175*freq[v]/max(freq.values()),y,color,max(2,int(h/size*.62)))
  for i,(date,A,B) in enumerate(E):
   x=120+803*i/(len(E)-1)
   for v in ([B] if k else A):
    y=y0+(size-v)*h/size
    d.rectangle((x,y-1,x+max(0,560/len(E)),y+1),color)
  t(1128,y0-30,f'Max {max(freq.values())}',24,lime,'rm')
  for year in sorted(set(date[:4] for date,A,B in E)):
   i=next(i for i,(date,A,B) in enumerate(E) if date.startswith(year))
   x=120+803*i/(len(E)-1)
   if i>0 and i/len(E)>.06 and i/len(E)<.97:
    line(x,y0-10,x,y0+h,'#48627d',1)
    if not k and i/len(E)>.07:t(x,356,year,20,grey,'mm')
  if not k:t(120,356,E[0][0][:4],20,grey)
 save(f'{w}W-{r}R','Left = draws in date order, one row per number. Right = appearances scaled to each pool’s peak.')
sheet.save('outputs/history-preview.png')
with open(out/'frequencies.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['first_draw','last_draw','draws','pool','number','hits','expected_hits','observed_over_expected'])
 for E,(w,r) in zip(era,pools):
  for pool,size in [('white',w),('red',r)]:
   freq=c.Counter(x for _,A,B in E for x in (A if pool=='white' else [B]))
   expected=sum(freq.values())/size
   for v in range(1,size+1):writer.writerow([E[0][0],E[-1][0],len(E),pool,v,freq[v],round(expected,5),round(freq[v]/expected,5)])
with open(out/'verification.txt','w') as f:
 print('POWERBALL  /  Main drawings only, by official draw date\n',file=f)
 print('3,898 scheduled dates, 3,898 unique results, 0 missing, 0 extra.\nWednesday and Saturday from April 22, 1992. Mondays added August 23, 2021. Cutoff December 23, 2026.\nAll draws contain five different white numbers and one red number within the indicated pools.\n',file=f)
 for E,(w,r) in zip(era,pools):
  print(E[0][0],E[-1][0],w,'white /',r,'red  |',len(E),'draws',file=f)
 print("""
Sources in draws.csv in order of preference
NY   https://data.ny.gov/d/d6yy-54nr
TB   https://github.com/tbeason/lotterywinners/blob/main/powerball_all_history.csv
JT   https://github.com/jt2002/Data-Science-for-Powerball/blob/master/powerball_numbers_since_1992.csv

TB contains 577 early dates without ball values. JT supplies those results.
JT and TB agree across 2,292 populated shared dates. NY and TB agree across 2,042 shared dates.
The first 577 results rely on the JT archive, with no second complete comparison for that period.
Rule history: https://www.lotterymigo.com/learn/history-of-powerball-and-mega-millions.html
Schedule: https://www.powerball.com/happy-30th-birthday-powerball
First drawing: https://www.delottery.com/Winning-Numbers/Search-Winners-Printable/1992/4/PowerBall

W and R are the counts of available white and red numbers. Each format begins with its first drawing.
Expected hits per number = drawings times 5 / white pool, or drawings / red pool.
For white pool N, jackpot combinations = choose(N,5) times red pool.
Birthday probability = choose(31,5) / choose(N,5).
Previous-draw overlap probability = 1 - choose(N-5,5) / choose(N,5).
Consecutive numbers probability = 1 - choose(N-4,5) / choose(N,5).
Red matching any white probability = 5 / N.
Each comparison resets at a format change. Chart 1 compresses adjacent draws to fit the image.
""",file=f)
with zipfile.ZipFile('outputs/powerball-history.zip','w',8) as z:
 for p in sorted(out.iterdir()):z.write(p,p.name)
 z.write('outputs/history-preview.png','preview.png')
with zipfile.ZipFile('outputs/powerball-history.zip') as z:assert z.testzip()==None and len(z.namelist())==23
