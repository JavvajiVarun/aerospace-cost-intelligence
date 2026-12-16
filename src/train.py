from pathlib import Path
import json, joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/processed/historical_costs_clean.csv')
features=['component','platform','material','supplier','complexity','weight_kg','quantity','manufacturing_hours','engineering_hours','year']
cat=['component','platform','material','supplier','complexity']; num=[c for c in features if c not in cat]
X=df[features]; y=df.actual_cost_usd
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
prep=ColumnTransformer([('cat',Pipeline([('imp',SimpleImputer(strategy='most_frequent')),('oh',OneHotEncoder(handle_unknown='ignore'))]),cat),('num',Pipeline([('imp',SimpleImputer(strategy='median')),('scale',StandardScaler())]),num)])
models={'Linear Regression':LinearRegression(),'Random Forest':RandomForestRegressor(n_estimators=250,random_state=42,n_jobs=-1),'XGBoost':XGBRegressor(n_estimators=400,max_depth=5,learning_rate=.05,subsample=.9,colsample_bytree=.9,objective='reg:squarederror',random_state=42,n_jobs=-1)}
results={}; best=None; best_mae=float('inf')
(ROOT/'models').mkdir(exist_ok=True)
for name,m in models.items():
    pipe=Pipeline([('prep',prep),('model',m)]); pipe.fit(Xtr,ytr); pred=pipe.predict(Xte)
    metrics={'MAE':float(mean_absolute_error(yte,pred)),'RMSE':float(mean_squared_error(yte,pred)**.5),'R2':float(r2_score(yte,pred))}; results[name]=metrics
    if metrics['MAE']<best_mae: best_mae=metrics['MAE']; best=(name,pipe)
joblib.dump(best[1],ROOT/'models/cost_model.joblib')
(ROOT/'models/metrics.json').write_text(json.dumps({'best_model':best[0],'models':results},indent=2))
print(json.dumps({'best_model':best[0],'models':results},indent=2))
