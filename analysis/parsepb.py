import pymupdf,re,collections as c,csv
doc=pymupdf.open('work/pretest.pdf')
lines=[]
for page in doc:
 words=sorted(page.get_text('words'),key=lambda w:(w[1],w[0]))
 ys=[]
 for x,y,_,_,word,*_ in words:
  if not ys or abs(y-ys[-1][0])>4:ys.append([y,[]])
  ys[-1][1].append((x,word))
 for _,cols in ys:
  parts=[w for x,w in sorted(cols)]
  if not parts:continue
  if any(ch.isdigit() for ch in parts[0]) or 'test' in ' '.join(parts).lower():
   lines.append([page.number+1,*parts])
print(len(lines),c.Counter(len(l) for l in lines),c.Counter(l[-1] for l in lines).most_common(30))
with open('work/records.tsv','w') as f:
 for line in lines:print(*line,sep='\t',file=f)
print([a for a in lines if len(a)!=14][:12])
