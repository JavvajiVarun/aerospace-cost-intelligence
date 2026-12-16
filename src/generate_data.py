from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(42)
n=1200
components=np.array(['Avionics Module','Hydraulic Pump','Actuator','Radar Assembly','Control Unit','Landing Gear Component'])
materials=np.array(['Aluminum','Titanium','Steel','Composite'])
platforms=np.array(['F-15','F/A-18','T-7A','KC-46'])
suppliers=np.array(['AeroWorks','Precision Dynamics','Skyline Systems','Vector Manufacturing'])
complexities=np.array(['Low','Medium','High'])

df=pd.DataFrame({
 'record_id':range(1,n+1),
 'component':rng.choice(components,n),
 'platform':rng.choice(platforms,n),
 'material':rng.choice(materials,n,p=[.35,.2,.25,.2]),
 'supplier':rng.choice(suppliers,n),
 'complexity':rng.choice(complexities,n,p=[.25,.5,.25]),
 'weight_kg':rng.uniform(20,1500,n).round(2),
 'quantity':rng.integers(1,150,n),
 'manufacturing_hours':rng.uniform(40,3000,n).round(1),
 'engineering_hours':rng.uniform(20,1800,n).round(1),
 'year':rng.integers(2018,2027,n)
})
mat={'Aluminum':1.0,'Titanium':1.65,'Steel':1.15,'Composite':1.4}
comp={'Low':1.0,'Medium':1.25,'High':1.6}
component={'Avionics Module':1.35,'Hydraulic Pump':1.05,'Actuator':1.0,'Radar Assembly':1.65,'Control Unit':1.2,'Landing Gear Component':1.25}
base=(df.weight_kg*70 + df.manufacturing_hours*95 + df.engineering_hours*125)
scale=df.material.map(mat)*df.complexity.map(comp)*df.component.map(component)
quantity_discount=1-np.minimum(df.quantity,100)*0.0018
noise=rng.normal(1,0.08,n)
df['actual_cost_usd']=(base*scale*quantity_discount*noise).clip(10000).round(2)
# deliberately dirty values
for i in rng.choice(n,45,replace=False): df.loc[i,'platform']=rng.choice(['F15','F 15','f-15'])
for i in rng.choice(n,35,replace=False): df.loc[i,'supplier']=df.loc[i,'supplier'].upper().replace(' ','_')
for i in rng.choice(n,25,replace=False): df.loc[i,'weight_kg']=np.nan
for i in rng.choice(n,20,replace=False): df.loc[i,'manufacturing_hours']=np.nan
raw=ROOT/'data/raw/historical_costs.csv'; raw.parent.mkdir(parents=True,exist_ok=True); df.to_csv(raw,index=False)

notes=[
('estimate_001.txt','Hydraulic Pump Cost Review','Historical hydraulic pump estimates show manufacturing labor, titanium content, and low production quantity as major cost drivers. Supplier transitions also increased qualification and engineering hours.'),
('estimate_002.txt','Avionics Module Estimate','Avionics module cost was driven by engineering labor, electronics complexity, testing requirements, and limited initial production quantities. Reuse of qualified designs reduced later engineering effort.'),
('estimate_003.txt','Radar Assembly Analysis','Radar assemblies had elevated cost due to high engineering hours, specialized materials, integration testing, and complex supplier components. Larger production lots reduced unit cost.'),
('estimate_004.txt','Cross Platform Normalization','Cross-platform analysis required standard platform names, common currency-year assumptions, consistent weight units, supplier normalization, and comparable labor categories before historical estimates could be compared.'),
('estimate_005.txt','Cost Model Validation','Estimating models were evaluated using MAE, RMSE, R-squared, residual analysis, and holdout validation. Analysts preferred interpretable cost drivers and traceable historical evidence alongside model accuracy.'),
('estimate_006.txt','Government Estimating Notes','Government estimating requires reproducible assumptions, documented data lineage, defensible methods, and clear explanations of major cost drivers. Historical analogies should identify relevant differences between programs.')]
(ROOT/'documents').mkdir(exist_ok=True)
for fn,title,body in notes: (ROOT/'documents'/fn).write_text(title+'\n\n'+body,encoding='utf-8')
print(raw)
