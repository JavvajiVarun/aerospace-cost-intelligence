from pathlib import Path
import joblib, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from .rag import answer
ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title='Aerospace Cost Intelligence API')
model=joblib.load(ROOT/'models/cost_model.joblib')
class Estimate(BaseModel):
 component:str; platform:str; material:str; supplier:str; complexity:str; weight_kg:float; quantity:int; manufacturing_hours:float; engineering_hours:float; year:int=2026
class Question(BaseModel): query:str
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/estimate')
def estimate(x:Estimate):
    pred=float(model.predict(pd.DataFrame([x.model_dump()]))[0]); return {'estimated_cost_usd':round(pred,2)}
@app.post('/ask')
def ask(q:Question): return answer(q.query)
