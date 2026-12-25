import csv,zipfile,collections as c,subprocess
from pathlib import Path
out=Path('outputs')
legacy=[a for a in csv.DictReader(open('work/machines/combined.csv')) if a['date']<'2005-08-31']
with open('work/early-machines.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(legacy[0])[:-1],extrasaction='ignore')
 w.writeheader();w.writerows(legacy)
records=list(csv.DictReader(open(out/'powerball-machine-log.csv')))
clean=[a for a in records if a['in_analysis']=='1']
assert len(clean)==4460 and len(records)==13608 and len(legacy)==1616
with open('work/equipment-frequency.csv','w') as f:
 w=csv.writer(f);w.writerow(['pool','group','id','draw_type','number','appearances','draws','expected_if_fair'])
 for color,cols,n in [('white',['white_'+str(i) for i in range(1,6)],69),('red',['red_ball'],26)]:
  for group in ('machine','set'):
   key=color+'_'+group
   for id_ in sorted({a[key] for a in clean}):
    for typ in ['pre','draw']:
     rows=[a for a in clean if a[key]==id_ and a['stage']==typ]
     freq=c.Counter(int(a[col]) for a in rows for col in cols)
     assert sum(freq.values())==len(rows)*len(cols)
     for num in range(1,n+1):w.writerow([color,group,id_,typ,num,freq[num],len(rows),round(len(rows)*len(cols)/n,4)])
p=subprocess.check_output(['work/perm'],text=True).splitlines()
with open('work/bias-checks.csv','w') as f:
 w=csv.writer(f);w.writerow(['group','all_results_p','official_only_p','first_white_all_results_p'])
 for k,row in zip(['white_machine','white_set','red_machine','red_set'],p):
  vals=row.split()[1:];w.writerow([k,*vals]+['']*(3-len(vals)))
Path('work/guide.txt').write_text('''Powerball drawing equipment and tests
Source: https://www.powerball.com/media-center
Official log: https://cdn.powerball.com/v01/media/powerball-pre-test.pdf
The included snapshot has 402 pages. It covers August 31, 2005 through December 21, 2026.
Page 195 shows the last published post-test on March 5, 2016. Page 402 shows four pre-tests and the prize draw for December 21, 2026. The PDF gives results after the fact and provides no time of advance publication.

The log CSV has 13,608 source rows in document order. Each white number column follows extraction order. The machine numbers and ball-set numbers are the identifiers printed in the log. Treat each color as a separate pool. A repeated ID does not establish physical continuity of the hardware. The stage column normalizes labels, including state suffixes on prize draws. Missing Power Play entries are blank. Dates are converted to ISO where possible. Source anomalies are retained and flagged. The date checks include scheduled dates missing from the log. Of 2,503 scheduled dates, 2,490 match on date and all six winning numbers in the independent results file. Schedule and number checks use the historical archive at https://github.com/tbeason/lotterywinners and NY Lottery https://data.ny.gov/d/d6yy-54nr.

The separate early-machines.csv has 1,616 additional rows from October 9, 2002 through May 7, 2005. These are historical reference rows, excluded from the tests. There is a gap of 32 scheduled draws before the August 2005 PDF starts.
Archived source: https://web.archive.org/web/20050511192402id_/http://www.powerball.com/powerball/testpb.doc

Bias checks
The analysis starts with the September 30, 2020 switch to Halogen II and solid foam. Of 929 scheduled sessions through the last log date, 892 qualified. Each included session has four pre-tests and a matching official draw, valid ball values, and consistent equipment IDs in the commonly observed ranges (13–16 for machines, 42–47 white sets, 27–32 red sets). Exclusion flags indicate data quality or uncertainty, not evidence of misconduct. Use in_analysis=1 to reproduce the sample.
Equipment change: https://www.powerball.com/exciting-enhancements-coming-powerball-draw-show

For each color, compare the numbers across machines by shuffling machine IDs within calendar year and ball set. For the ball-set comparison, shuffle set IDs within year and machine. Keep all five outcomes on a date together. For each comparison, sum squared number counts divided by session count across equipment IDs and numbers. This is equivalent to ranking by a Pearson statistic with fixed margins. The p-values include the observed assignment and 9,999 random permutations. The first-white test uses only the first column of each five-white result. Official-only checks use one drawing per session. Larger p-values indicate the observed variation was common under shuffling. All tests were exploratory. Small effects, transient differences and specific machine–set interactions could escape detection.

To reproduce the permutations compile perm.cpp with C++17. Run from the folder containing the work subfolder. Each row of work/matrix.txt lists year, white machine, white set, red machine, red set, then five groups of six balls in order (four tests followed by the prize draw). Output rows follow bias-checks.csv in order, numbered from zero. Random sequences may vary with the standard library.
''')
with zipfile.ZipFile(out/'powerball-equipment.zip','w',8) as z:
 for name in ['powerball-machine-log.csv','machine-date-checks.csv']:z.write(out/name,name)
 for name in ['early-machines.csv','equipment-frequency.csv','bias-checks.csv','pretest.pdf','guide.txt','perm.cpp','matrix.txt']:z.write('work/'+name,'work/'+name if name=='matrix.txt' else name)
with zipfile.ZipFile(out/'powerball-equipment.zip') as z:assert z.testzip() is None
print(p)
