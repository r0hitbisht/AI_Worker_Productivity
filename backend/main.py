from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/metrics")
def get_metrics(db: Session = Depends(get_db)):
    events = db.query(models.Event).all()
    workers = db.query(models.Worker).all()
    stations = db.query(models.Workstation).all()
    
    # Here, workstation_id has been used, which matches with the model.
    df = pd.DataFrame([{"w_id": e.worker_id, "s_id": e.workstation_id, "type": e.event_type, "count": e.count} for e in events])
    
    worker_stats = []
    for w in workers:
        w_df = df[df['w_id'] == w.id] if not df.empty else pd.DataFrame()
        units = w_df[w_df['type'] == 'product_count']['count'].sum() if not w_df.empty else 0
        worker_stats.append({
            "name": w.name,
            "units": int(units),
            "efficiency": round(float(units / 40) * 100, 1) if units > 0 else 0,
            "uph": round(float(units / 8), 2)
        })
        
    station_stats = []
    for s in stations:
        s_df = df[df['s_id'] == s.id] if not df.empty else pd.DataFrame()
        station_stats.append({
            "id": s.id,
            "utilization": len(s_df) * 15 if not s_df.empty else 20
        })
        
    return {
        "factory_health": 85,
        "worker_metrics": worker_stats,
        "station_metrics": station_stats
    }