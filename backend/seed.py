from .database import SessionLocal, engine
from . import models

def seed_data():
    models.Base.metadata.drop_all(bind=engine)
    models.Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Create 6 workers and 6 stations
    for i in range(1, 7):
        worker = models.Worker(id=f"W{i}", name=f"Worker {i}")
        station = models.Workstation(id=f"S{i}", name=f"Station {i}")
        db.add(worker)
        db.add(station)

        # Add one event for each worker
        db.add(models.Event(
            worker_id=f"W{i}",
            workstation_id=f"S{i}",
            event_type="product_count",
            count=25 + i,
            confidence=0.95
        ))

    db.commit()
    db.close()
    print("✅ Database refreshed with 6 Workers & Stations!")

if __name__ == "__main__":
    seed_data()