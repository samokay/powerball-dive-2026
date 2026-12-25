import collections as c,csv,itertools as it,math
data=list(csv.reader(open('outputs/powerball.csv')))[1:]
dates=[a[0] for a in data]
W=[list(map(int,a[1:6])) for a in data]
R=[int(a[6]) for a in data]
P=c.Counter(p for a in W for p in it.combinations(a,2))
adj=[any(y==x+1 for x,y in zip(a,a[1:])) for a in W]
over=[len(set(a)&set(b)) for a,b in zip(W,W[1:])]
S=list(map(sum,W))
O=[sum(v%2 for v in a) for a in W]
gaps=[]
for v in range(1,70):
 ids=[i for i,a in enumerate(W) if v in a]
 gaps.extend((j-i-1,v,i,j) for i,j in zip(ids,ids[1:]))
print(P.most_common(5),len(P),sum(adj),c.Counter(over),min(S),max(S),c.Counter(O),sorted(gaps)[-3:],sum(a==b for a,b in zip(R,R[1:])))
