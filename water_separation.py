"""Recreate Table S1h from paired journey times and the derived spatial measures."""
from pathlib import Path
import csv,gzip
from collections import defaultdict
from itertools import zip_longest
D=Path(__file__).resolve().parent/'data'
names={671:'Liujiaxia',573:'Tingzikou',6909:'Three Gorges',668:'Ankang',5706:'Geheyan',24684:'Lingjintan',5494:'Danjiangkou',5466:'Dongjiang',320:'Wangying',6072:'Shuikou',148:'Xin’anjiang',24733:'Tankeng'}
def ratio(a,b):return a/b if b else None
def records():
 with gzip.open(D/'journeys.csv.gz','rt') as f,gzip.open(D/'water_separation.csv.gz','rt') as g:
  for i,(a,b) in enumerate(zip_longest(csv.DictReader(f),csv.DictReader(g)),1):
   assert int(b['journey_row'])==i
   if not a['road_min']:continue
   yield (int(a['reservoir_id']),float(a['population']),float(a['road_min']),float(a['multimodal_min']),float(b['water_m']),float(b['direct_m']),float(b['same_m']) if b['same_m'] else None)
def results():
 data=list(records());counts=[];detours=[]
 for k,label in [(0,'All areas'),*names.items(),(-1,'Excluding Three Gorges')]:
  cells=[r for r in data if k==0 or r[0]==k or (k==-1 and r[0]!=6909)]
  for limit in ([.01,100,500] if k==0 else [.01]):
   n=[0.,0.];b=[0.,0.]
   for area,p,road,multi,length,dist,same in cells:
    if road<=60:continue
    j=int(length>.01 if limit==.01 else length>=limit)
    n[j]+=p
    if road-multi>1e-6:b[j]+=p
   counts.append([label,'Any' if limit==.01 else f'≥{limit} m',sum(n),n[1],n[0],ratio(n[1],sum(n)),sum(b),b[1],b[0],ratio(b[1],sum(b)),ratio(sum(b),sum(n)),ratio(b[1],n[1]),ratio(b[0],n[0])])
   counts[-1].append(ratio(counts[-1][-2],counts[-1][-1]) if all(n) else None)
  for width in ([1,2,5] if k==0 else [1]):
   pools=defaultdict(lambda:[0.,0.,0.,0.]);valid=eligible=0
   for area,p,road,multi,length,dist,same in cells:
    if same is None:continue
    valid+=p
    j=int(length>.01)
    if j:eligible+=p
    z=pools[area,int(dist/(width*1000))]
    z[j]+=p;z[2+j]+=p*(same-dist)/1000
   groups=[z for z in pools.values() if z[0] and z[1]]
   base=sum(z[1] for z in groups)
   exposed=sum(z[3] for z in groups)/base
   other=sum(z[2]*z[1]/z[0] for z in groups)/base
   detours.append([label,width,valid,eligible,base,ratio(base,eligible),exposed,other,exposed-other])
 return counts,detours
if __name__=='__main__':
 for panel in results():
  for r in panel:print(*[round(v,6) if isinstance(v,float) else v for v in r])
