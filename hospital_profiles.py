"""Summarise Table 1 using the area inventory counts and the Table S3 profiles."""
import csv
from decimal import Decimal,ROUND_HALF_UP
from pathlib import Path
from statistics import median
from water_separation import names
D=Path(__file__).resolve().parent/'data'
def read(name):
 with (D/(name+'.csv')).open(encoding='utf-8',newline='') as f:
  return list(csv.DictReader(f))
def summary():
 records=read('hospital_profiles')
 refs={(r['ID'],r['Measure']) for r in read('hospital_sources')}
 inventory={r['area']:r for r in read('site_counts')}
 metrics=['MRI','Haemodialysis','Stroke centre']
 assert len(records)==len(set(r['ID'] for r in records))==70
 for r in records:
  assert (r['ID'],'Beds') in refs
  assert set(r['Reservoir area'].split(', '))<=set(inventory)
  for m in metrics:
   assert r[m] in ('Documented','Unconfirmed')
   if r[m]=='Documented':assert (r['ID'],m) in refs
 # Each shared location belongs to exactly two areas in Table S1f.
 total=sum(int(r['sites']) for r in inventory.values())-sum(int(r['shared_sites']) for r in inventory.values())//2
 for name in [*names.values(),'Overall']:
  rows=[r for r in records if name=='Overall' or name in r['Reservoir area'].split(', ')]
  n=len(rows)
  sites=total if name=='Overall' else int(inventory[name]['sites'])
  beds=int(Decimal(str(median(int(r['Reported beds']) for r in rows))).quantize(Decimal(1),rounding=ROUND_HALF_UP))
  counts=[sum(r[m]=='Documented' for r in rows) for m in metrics]
  yield [name,sites,n,beds,*[f'{v}/{n}'+(f' ({v/n:.1%})' if name=='Overall' else '') for v in counts]]
if __name__=='__main__':
 print('Area','Sites','Hospitals','Median beds','MRI','Haemodialysis','Stroke centre',sep='\t')
 for row in summary():print(*row,sep='\t')
