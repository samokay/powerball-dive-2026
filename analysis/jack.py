from wins import *
import json
from pathlib import Path
page=Path('work/page.html').read_text()
style=page[page.index('<style>'):page.index('</style>')]
out=Path('outputs')
with open(out/'jackpots.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['date','format_white_red','jackpot_tickets','jackpot_usd','cash_usd','prior_consecutive_misses','white1','white2','white3','white4','white5','red'])
 gap=0
 for x,a in zip(data,draws):
  wr.writerow([*x[:4],x[4] or '',gap,*list(a.values())[1:7]])
  gap=0 if x[2] else gap+1
content='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Who hit the jackpot? | Powerball</title>'''+style+'''
.chart{display:grid;grid-template-columns:110px 1fr 1fr;gap:20px;align-items:center;margin:28px 0}.chart div{position:relative}.chart b{display:block;height:18px;background:var(--blue);margin-top:6px}.chart .money b{background:var(--lime)}.chart small{display:block}.chart strong{color:var(--blue)}.chart .money strong{color:var(--lime)}.years{display:flex;align-items:end;height:300px;gap:3px;border-bottom:1px solid var(--line)}.years button{flex:1;padding:0;border:0;border-radius:0;background:var(--blue);min-width:0}.years button:hover,.years button:focus,.years button.on{background:var(--lime)}.years button.big{background:#ff7766}.years button.big.on{background:var(--lime)}#detail{min-height:65px;color:var(--lime)}h1{font-size:clamp(50px,6.4vw,92px)}.intro{max-width:900px;padding:50px 0}.intro p{font-size:21px}.chart>div:nth-child(-n+3){font-size:15px;color:var(--muted)}@media(max-width:650px){.chart{grid-template-columns:73px 1fr 1fr;gap:18px 10px;font-size:14px}.chart small{font-size:12px}.years{gap:1px}td,th{font-size:12px}}
</style><header><strong>POWERBALL &nbsp; / &nbsp; JACKPOTS</strong><nav><a href="#formats">Formats</a><a href="#annual">Years</a><a href="#wins">Wins</a></nav></header>
<main><div class="intro"><div class="cap">April 22, 1992 — December 23, 2026</div><h1>3,898 drawings.<br><em>382 jackpot hits.</em></h1><p>430 tickets matched all six numbers. In 40 drawings, more than one ticket shared the top prize. The other 3,516 drawings had no jackpot winner.</p></div>
<section class="section" id="formats"><div class="cap">Seven game formats</div><h2>Bigger jackpots, fewer hits per draw</h2><p>From the original format to the latest, the median jackpot on winning nights rose from $23 million to $246 million. The share of drawings with a winner dropped from 14.9% to 5.4%.</p>
<div class="chart"><div>White / red</div><div>Draws with a winner · 0–16%</div><div>Median jackpot won · $0–250M</div>'''
for k in dict.fromkeys(x[1] for x in data):
 a=[x for x in data if x[1]==k];b=[x for x in a if x[2]];p=len(b)/len(a);m=st.median(x[3] for x in b)/1e6
 content+=f'<div>{k}<small>{a[0][0][:4]}–{a[-1][0][:4]}</small></div><div><strong>{p:.1%}</strong> <small>{len(b)} of {len(a):,}</small><b style="width:{p*625}%"></b></div><div class="money"><strong>${m:g}M</strong><small>{sum(x[2] for x in b)} winning tickets</small><b style="width:{m/2.5}%"></b></div>'
content+='''</div><small>These rates describe all tickets in a drawing. Ticket sales and the number of combinations both affect whether anyone wins. Amounts are advertised annuities in nominal dollars, before any split or tax.</small></section>
<section id="annual" class="section"><div class="cap">Year by year</div><h2>When did the jackpot hit?</h2><p>Select a year to inspect its winning draws. The tallest bar sets the scale. The first and last years cover only the dates in the archive.</p><div class="years">'''
years=range(1992,2027)
freq=c.Counter(x[0][:4] for x in wins)
for year in years:
 n=freq[str(year)]
 content+=f'<button title="{year} · {n} winning draws" aria-label="{year}, {n} winning draws" onclick="pick({year})" style="height:{100*n/max(freq.values())}%"></button>'
content+='''</div><div class="row"><small>1992</small><small>2026</small></div><p id="detail"></p></section>
<section class="section"><div class="cap">The longest wait</div><h2>46 draws without a winner</h2><p>After two tickets split the September 6, 2025 jackpot, the next 46 drawings went without a jackpot hit. A single ticket ended the streak on December 24, 2025 with a $1.82 billion jackpot.</p>
<h2>Same numbers, different outcomes</h2><p>15 · 22 · 24 · 32 · 39 and red 18 came up twice. On <a href="https://www.powerball.com/draw-result?date=1993-04-03&gc=powerball">April 3, 1993</a>, nobody matched them all. On <a href="https://www.powerball.com/draw-result?date=2000-12-27&gc=powerball">December 27, 2000</a>, two tickets shared $33 million.</p></section>
<section class="section" id="wins"><div class="row"><h2>Winning drawings</h2><select id="year" aria-label="Filter winning drawings by year"><option value="">All years</option>'''+''.join(f'<option>{y}</option>' for y in reversed(years))+'''</select></div><p>Choose a date to open the official drawing. Amounts show the full jackpot before any split. A dash means the cash value was unavailable.</p><table><thead><tr><th>Date</th><th>Jackpot</th><th>Cash</th><th>Tickets</th><th>Prior misses</th></tr></thead><tbody>'''
for i,x in reversed(list(enumerate(wins))):
 date,fmt,n,amt,cash=x
 gap=data.index(x)-data.index(wins[i-1])-1 if i else 0
 content+=f'<tr data-y="{date[:4]}"><td><a href="https://www.powerball.com/draw-result?date={date}&gc=powerball">{date}</a></td><td>${amt/1e6:,.1f}M</td><td>'+('$'+f'{cash/1e6:,.1f}M' if cash else '—')+f'</td><td>{n}</td><td>{gap}</td></tr>'
content+='''</tbody></table><p>Source: <a href="https://github.com/tbeason/lotterywinners">historical Powerball results</a>, matched by date to the 3,898-draw archive. Winning tickets count main-game jackpot matches regardless of claim status. Prior misses count consecutive draws with no jackpot hit since the last win.</p></section></main><script>
const stats='''+json.dumps({str(y):[len([x for x in data if x[0][:4]==str(y)]),freq[str(y)],sum(x[2] for x in wins if x[0][:4]==str(y)),max(x[3] for x in wins if x[0][:4]==str(y))/1e6] for y in years})+''';
const year=document.querySelector('#year');
function pick(y){
 year.value=String(y);
 document.querySelectorAll('tbody tr').forEach(row=>row.hidden=!!y&&row.dataset.y!=y);
 document.querySelectorAll('.years button').forEach((b,i)=>b.classList.toggle('on',i+1992==y));
 const [d,w,t,m]=stats[y]||[3898,382,430,2040];
 document.querySelector('#detail').textContent=(y||'All years')+' · '+w+' of '+d+' draws had a jackpot winner · '+t+' winning tickets · Largest win $'+m.toLocaleString('en-US')+'M';
}
year.onchange=()=>pick(year.value);pick('');
</script></html>'''
assert content.count('<tr data-y')==382
(out/'jackpots.html').write_text(content)
