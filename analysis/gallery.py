from stats import *
from PIL import Image,ImageDraw,ImageFont,ImageColor
from functools import lru_cache
import zipfile
navy='#0d1928'; ivory='#fff7e5'; green='#dcff53'; coral='#ff6857'; blue='#66daf5'; grey='#acbece'; dim='#354960'
@lru_cache(None)
def font(s,i):return ImageFont.truetype('/System/Library/Fonts/Avenir Next Condensed.ttc',s,index=i)
def label(x,y,msg,s,col=ivory,anchor='lm',i=0):
 msg=str(msg);f=font(s,i)
 while d.textlength(msg,font=f)> (1138-x if anchor=='lm' else 1110 if anchor=='mm' else x-60):
  s-=1;f=font(s,i)
 d.text((x,y),msg,font=f,anchor=anchor,fill=col)
def circle(x,y,r,col):d.ellipse((x-r,y-r,x+r,y+r),col)
def line(x,y,X,Y,col=dim,sw=2):d.line((x,y,X,Y),col,sw)
def start(num,title,sub):
 global im,d,k
 k=num;im=Image.new('RGB',(1200,1500),navy);d=ImageDraw.Draw(im)
 label(62,61,'POWERBALL    /    FIVE YEARS IN NUMBERS',30,green)
 label(1138,61,f'{k:02}    /    12',30,green,'rm')
 line(62,102,1138,102)
 label(58,186,title,103,ivory,'lm',8)
 label(63,292,sub,41,ivory,'lm',5)
def save(note):
 label(62,1367,note,33,grey,'lm',5)
 line(62,1417,1138,1417)
 label(62,1457,'NY LOTTERY    /    783 MAIN DRAWS',27)
 label(1138,1457,'25 DEC 2021 – 23 DEC 2026',27,ivory,'rm')
 im.save(f'outputs/{k:02}-{names[k-1]}.png')
 sheet.paste(im.resize((240,300)),((k-1)%4*248,(k-1)//4*308))
def grid(flags):
 for i,v in enumerate(flags):
  x=96+i%29*36;y=435+i//29*33
  circle(x,y,13 if v else 10,green if v else '#51667d')
  if v:circle(x,y,5,navy)
def blend(a,b,u):
 return tuple(round(x+(y-x)*u) for x,y in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
names='all-draws white-balls red-balls pairs repeats neighbors sums odd-even drought birthdays double-duty monthly'.split()
sheet=Image.new('RGB',(984,916),'#738393')
start(1,'EVERY WINNING NUMBER','Five white balls and one red Powerball per drawing.')
for j,(pool,offset,col) in enumerate([(W,392,ivory),([[v] for v in R],1102,coral)]):
 for n in range(1,70 if not j else 27):
  y=offset+(n-1)*(9.7 if not j else 8)
  if n==1 or n%10==0 or n in [69 if not j else 26]:label(98,y,n,21,grey,'rm')
  for i,a in enumerate(pool):
   if n in a:
    x=119+i*1.29
    d.rectangle((x,y-3,x+1,y+3),col)
for year in range(2022,2027):
 x=119+next(i for i,v in enumerate(dates) if v.startswith(str(year)))*1.29
 line(x,378,x,1311,'#425164',1);label(x+5,354,year,23,green)
save('Each column is one draw. Rows show white numbers above and red below.')
for k,pool,count,cols,col in [(2,list(it.chain(*W)),69,3,blue),(3,R,26,2,coral)]:
 freq=c.Counter(pool);rank=sorted(freq,key=lambda v:(-freq[v],v))
 start(k,f'NO. {rank[0]} LED THE '+('WHITE BALLS' if k==2 else 'RED BALLS'),f'Number {rank[0]} appeared {freq[rank[0]]} times. The average was {len(pool)/count:.1f} per number.')
 h=count//cols; width=1080//cols
 for i,v in enumerate(rank):
  x=62+i//h*width;y=380+i%h*(902/(h-1));rad=17 if k==2 else 27
  circle(x+rad,y,rad,ivory if k==2 else coral)
  label(x+rad,y,v,23 if k==2 else 33,navy,'mm')
  left=x+rad*2+15
  d.rectangle((left,y-rad*.45,left+(width-2*rad-102)*freq[v]/max(freq.values()),y+rad*.45),green if i==0 else col)
  label(x+width-37,y,freq[v],28 if k==2 else 38,green if not i else ivory,'rm')
 save('Read down each column, then across. Bars show appearances from zero.')
start(4,'TWO PAIRS TIED FOR FIRST','6 + 28 and 6 + 33 each appeared together 11 times.')
for a in range(1,69):
 for b in range(a+1,70):
  x=104+(b-2)*14.8;y=380+(a-1)*13.4;n=P[a,b]
  d.rectangle((x,y,x+12,y+11),blend(dim,blue,n/10) if n<11 else green)
 if a==1 or a%10==0:label(91,385+(a-1)*13.4,a,23,grey,'rm')
for b in [2,10,20,30,40,50,60,69]:label(110+(b-2)*14.8,350,b,23,grey,'mm')
for n in range(12):
 x=180+n*76;d.rectangle((x,1250,x+60,1270),blend(dim,blue,n/10) if n<11 else green);label(x+30,1298,n,24,ivory,'mm')
save('Row = smaller white ball. Column = larger white ball. Color counts draws together.')
def bars(counts,labels):
 for i,(v,txt) in enumerate(zip(counts,labels)):
  y=420+i*160
  label(65,y,txt,41)
  x=311;end=x+710*v/max(counts)
  line(x,y,1021,y,dim,46)
  if v:line(x,y,end,y,green if v==max(counts) else blue,46)
  label(1135,y,v,45,ivory,'rm')
start(5,'DID ANY NUMBERS REPEAT?','258 of 782 draws shared a white ball with the previous draw.')
bars([over.count(i) for i in range(6)],[f'{i} repeated' for i in range(6)])
save('The first draw has no earlier draw in this window. Red repeated 22 times.')
start(6,'NEXT-DOOR NUMBERS','201 draws had consecutive white balls. Here’s every possible pair.')
for i in range(68):
 x=62+i//17*270;y=385+i%17*56
 v=P[i+1,i+2]
 label(x,y,f'{i+1}–{i+2}',29)
 for j in range(v):circle(x+92+14*j,y,6,green)
 label(x+242,y,v,28,ivory,'rm')
save('One dot per appearance. A single draw can contain several neighboring pairs.')
start(7,'THE SUM OF FIVE BALLS','The smallest total was 59. The largest was 299.')
bins=c.Counter(v//10 for v in S)
for i in range(25):
 x=99+i*42
 for j in range(bins[i+5]):circle(x,1250-j*min(12,820/max(bins.values())),5,green if i+5==17 else blue)
 if i%2==0:label(x,1301,(i+5)*10,25,ivory,'mm')
save('One dot per draw. Labels mark the start of each group of ten. Lime = 170–179.')
start(8,'A PERFECT TIE AT THE EDGES','24 draws were all odd. Another 24 were all even.')
bars([O.count(i) for i in range(6)],[f'{i} odd, {5-i} even' for i in range(6)])
save('Counting the five white balls only. Each bar shows the number of drawings.')
start(9,'55 WENT MISSING','Between two appearances, number 55 skipped 85 draws.')
for i,(g,v,a,b) in enumerate(sorted(gaps,reverse=True)[:10]):
 y=394+i*98
 circle(101,y,32,ivory);label(101,y,v,36,navy,'mm')
 label(165,y,dates[a]+'   /   '+dates[b],28)
 line(535,y,535+g*6.1,y,green if i==0 else blue,27)
 label(1133,y,g,39,ivory,'rm')
save('Longest gaps between hits, in draws. Dates show the two hits bounding each gap.')
start(10,'THE BIRTHDAY TEST','Only 12 draws had all five white balls between 1 and 31.')
grid([max(a)<=31 for a in W])
save('One dot per draw, oldest first. Rings mark draws that fit the birthday range.')
start(11,'ONE NUMBER, TWO COLORS','48 times, the red Powerball also appeared among the white balls.')
for i,(date,v) in enumerate((date,v) for date,a,v in zip(dates,W,R) if v in a):
 x=65+i//12*271;y=395+i%12*81
 circle(x+24,y,24,ivory);circle(x+69,y,24,coral)
 for xx in [x+24,x+69]:label(xx,y,v,28,navy,'mm')
 label(x+107,y,date[2:].replace('-','/'),29)
save('Dates use YY/MM/DD. The two pools overlap on numbers 1 through 26.')
start(12,'WHEN EACH NUMBER HIT','Monthly appearances of every white ball and red Powerball.')
months=sorted(set(v[:7] for v in dates))
for j,(pool,count,y0,col) in enumerate([(W,69,388,blue),([[v] for v in R],26,1024,coral)]):
 for m,month in enumerate(months):
  x=112+m*16.6
  freq=c.Counter(v for date,a in zip(dates,pool) if date[:7]==month for v in a)
  if month.endswith('01'):label(x,353,month[:4],26,green)
  for v in range(1,count+1):
   y=y0+(v-1)*8.8
   if m==0 and (v==1 or v%10==0 or v==count):label(99,y,v,21,grey,'rm')
   d.rectangle((x,y,x+14,y+6),blend('#223349',col,min(1,freq[v]/4)))
for n in range(5):
 x=330+n*120
 for j,col in enumerate([blue,coral]):d.rectangle((x,1274+j*17,x+40,1287+j*17),blend('#223349',col,n/4))
 label(x+51,1290,str(n)+('+' if n==4 else ''),27)
save('White balls above, red below. Both December endpoints cover partial months.')
sheet.save('outputs/gallery.png')
with zipfile.ZipFile('outputs/powerball-charts.zip','w',8) as z:
 for i,name in enumerate(names,1):
  file=f'{i:02}-{name}.png';z.write('outputs/'+file,file)
 for file in ['powerball.csv','gallery.png']:z.write('outputs/'+file,file)
