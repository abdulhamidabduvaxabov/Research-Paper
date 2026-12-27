import fitz, csv, sys,hashlib
file=sys.argv[1]
assert hashlib.sha256(open(file,'rb').read()).hexdigest()=='367eb2bb4307b1f78d862995d9641f6298ffe0eed695adf894bb6d09fcdbba46'
doc=fitz.open(file)
p=doc[57]
assert 'B2.1.1' in p.get_text()
bars=sorted((r.x0,r.height,a['fill'][0]) for a in p.get_drawings() if a['fill'] and 19<(r:=a['rect']).width<21 and abs(r.y1-619.68)<.1)
assert len(bars)==13
# Consecutive y-axis labels are 20 percentage points apart.
ticks=sorted(w[1] for w in p.get_text('words') if w[0]<75 and 480<w[1]<600 and w[4] in ('20','40','60','80','100'))
scale=(ticks[-1]-ticks[0])/.8
assert len(ticks)==5 and 129<scale<131
with open('rates.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['group','series','x_pt','height_pt','full_scale_pt','percent'])
 for (x,h,c),g in zip(bars,[1,1,2,2,3,3,4,4,5,5,6,7,9]):
  w.writerow([g,'E' if c<.3 else 'U',x,h,scale,round(100*h/scale,1)])
