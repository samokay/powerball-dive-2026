from pathlib import Path
import json,base64,html
p=Path('outputs/history')
pics=['data:image/png;base64,'+base64.b64encode(x.read_bytes()).decode() for x in sorted(p.glob('*.png'))]
assert len(pics)==19
notes=html.escape((p/'verification.txt').read_text())
page=Path('work/page.html').read_text().replace('NOTES_HERE',notes).replace('CSV_HERE',json.dumps((p/'draws.csv').read_text())).replace('PICS_HERE',json.dumps(pics))
Path('outputs/powerball.html').write_text(page)
Path('work/test.js').write_text(page.split('<script>')[1].split('</script>')[0])
