from PIL import Image,ImageDraw,ImageFont
import csv
from collections import Counter
data=list(csv.DictReader(open('work/by_num.csv')))
leaders=sorted(data[:69],key=lambda r:-int(r['post_early']))[:5]
assert len(data)==95
print([(r['number'],r['post_early'],r['post_late']) for r in leaders])
ink='#0c1929';paper='#fff8e8';lime='#d8ff51';blue='#6be3ef';muted='#b2c5d6';line='#33475c'
im=Image.new('RGB',(1200,1440),ink);d=ImageDraw.Draw(im)
def t(x,y,s,size,c=paper,anc='lm',face=0):
 s=str(s)
 f=ImageFont.truetype('/System/Library/Fonts/Avenir Next Condensed.ttc',size,index=face)
 assert d.textlength(s,font=f)<1100
 d.text((x,y),s,font=f,fill=c,anchor=anc)
t(62,60,'POWERBALL    /    THE 2020 MACHINE CHANGE',30,lime)
t(1138,60,'930 DRAWS',30,lime,'rm')
d.line((62,108,1138,108),line,2)
t(56,190,'DID THE HOT NUMBERS',102,paper,'lm',8)
t(56,294,'STAY HOT?',108,lime,'lm',8)
t(62,405,'I took the five most common white balls in the first 465 draws',39,paper,'lm',5)
t(62,458,'after the switch and tracked them for the next 465.',39,paper,'lm',5)
for x,color,txt in [(63,lime,'First 465 draws'),(379,blue,'Next 465 draws')]:
 d.rectangle((x,536,x+37,559),color);t(x+55,549,txt,32)
t(1137,549,'Expected per ball   33.7',31,muted,'rm')
for i,row in enumerate(leaders):
 y=668+i*122
 d.ellipse((65,y-40,145,y+40),paper);t(105,y,row['number'],41,ink,'mm')
 for shift,field,color in [(-21,'post_early',lime),(21,'post_late',blue)]:
  v=int(row[field]);x=188+v*18
  d.rectangle((188,y+shift-15,x,y+shift+15),color);t(x+16,y+shift,v,34,color)
x=188+465*5/69*18
for y in range(606,1216,14):d.line((x,y,x,y+7),paper,4)
t(62,1270,'Together they went from 231 hits to 158. A fixed group of five averages 168.',33,paper)
d.line((62,1330,1138,1330),line,2)
t(62,1380,'NY LOTTERY    /    MAIN DRAWS',26,muted)
t(1138,1380,'30 SEP 2020 – 03 JAN 2024     /     06 JAN 2024 – 23 DEC 2026',24,muted,'rm')
im.save('outputs/powerball-machine-test.png')
im.resize((420,504)).save('work/machine-thumb.png')
