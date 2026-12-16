from pathlib import Path
import sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]

def clean(df):
    x=df.copy()
    x['platform']=x['platform'].replace({'F15':'F-15','F 15':'F-15','f-15':'F-15'}).str.upper()
    x['supplier']=x['supplier'].str.replace('_',' ',regex=False).str.title().str.strip()
    for c in ['weight_kg','manufacturing_hours','engineering_hours']:
        x[c]=pd.to_numeric(x[c],errors='coerce')
        x[c]=x[c].fillna(x.groupby('component')[c].transform('median')).fillna(x[c].median())
    x=x.drop_duplicates('record_id')
    return x

def main():
    raw=pd.read_csv(ROOT/'data/raw/historical_costs.csv')
    out=clean(raw)
    p=ROOT/'data/processed/historical_costs_clean.csv'; p.parent.mkdir(parents=True,exist_ok=True); out.to_csv(p,index=False)
    con=sqlite3.connect(ROOT/'data/processed/costs.db'); out.to_sql('historical_costs',con,if_exists='replace',index=False); con.close()
    print(f'clean rows={len(out)} -> {p}')
if __name__=='__main__': main()
