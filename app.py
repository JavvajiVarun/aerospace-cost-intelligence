from pathlib import Path
import json, joblib, pandas as pd, streamlit as st
from src.rag import answer
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='Aerospace Cost Intelligence',layout='wide')
st.title('Aerospace Cost Intelligence')
st.caption('Cost modeling + normalized historical data + retrieval-grounded estimating knowledge')
model=joblib.load(ROOT/'models/cost_model.joblib')
metrics=json.loads((ROOT/'models/metrics.json').read_text())
t1,t2,t3=st.tabs(['Cost Estimator','Model Performance','AI Cost Analyst'])
with t1:
    c1,c2,c3=st.columns(3)
    component=c1.selectbox('Component',['Avionics Module','Hydraulic Pump','Actuator','Radar Assembly','Control Unit','Landing Gear Component'])
    platform=c1.selectbox('Platform',['F-15','F/A-18','T-7A','KC-46'])
    material=c2.selectbox('Material',['Aluminum','Titanium','Steel','Composite']); complexity=c2.selectbox('Complexity',['Low','Medium','High'])
    supplier=c3.selectbox('Supplier',['Aeroworks','Precision Dynamics','Skyline Systems','Vector Manufacturing']); quantity=c3.number_input('Quantity',1,500,25)
    weight=st.number_input('Weight (kg)',1.0,5000.0,145.0); mh=st.number_input('Manufacturing hours',1.0,10000.0,420.0); eh=st.number_input('Engineering hours',1.0,10000.0,300.0)
    if st.button('Estimate Cost',type='primary'):
        row=pd.DataFrame([dict(component=component,platform=platform,material=material,supplier=supplier,complexity=complexity,weight_kg=weight,quantity=quantity,manufacturing_hours=mh,engineering_hours=eh,year=2026)])
        pred=float(model.predict(row)[0]); st.metric('Predicted Cost',f'${pred:,.0f}'); st.info('Demo estimate generated from synthetic historical data. Do not use for real procurement decisions.')
with t2:
    st.subheader(f"Selected model: {metrics['best_model']}")
    st.dataframe(pd.DataFrame(metrics['models']).T.style.format({'MAE':'${:,.0f}','RMSE':'${:,.0f}','R2':'{:.3f}'}),use_container_width=True)
with t3:
    q=st.text_input('Ask about historical estimating evidence','What drives hydraulic pump costs?')
    if st.button('Search Historical Evidence'):
        r=answer(q); st.write(r['answer']); st.write('Sources:',', '.join(r['sources']))
