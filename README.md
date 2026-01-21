# AI-Powered Factory Productivity Dashboard

### 1. Project Overview
This is a production-style full-stack web application designed to monitor factory worker productivity. It ingests AI-generated events from CCTV cameras (simulated), stores them in a database, and computes real-time metrics for workers and workstations.

### 2. Architecture (Section 7.1)
The system follows a standard MLOps data pipeline:
* **Edge Layer:** CCTV cameras with CV models generate events in JSON format.
* **Ingestion Layer:** FastAPI endpoints receive these events.
* **Storage Layer:** SQLite database persists worker, workstation, and event data.
* **Presentation Layer:** A responsive JS dashboard fetches metrics via REST APIs and displays them.

### 3. Database Schema (Section 3)
* **Workers Table:** Stores `worker_id` and `name`.
* **Workstations Table:** Stores `station_id` and `type`.
* **AI Events Table:** Stores timestamps, worker/station IDs, event types (working, idle, product_count), and confidence scores.

### 4. Theoretical Q&A (MLOps Assessment - Section 7)

**Q1: Handling Data Issues (Connectivity/Duplicates/Out-of-order)**
* **Duplicates:** I would implement an idempotency key (unique event ID) to ensure the same event isn't counted twice.
* **Connectivity:** Use a message queue (like RabbitMQ) to buffer events at the edge so they can be sent once the connection is restored.
* **Out of Order:** Events are processed based on their `timestamp` field rather than the time they arrive at the server.

**Q2: Model Management (Versioning/Drift)**
* **Versioning:** Use DVC (Data Version Control) or MLflow to track which model version generated which event.
* **Drift:** Monitor the average `confidence` score. If it drops significantly, it indicates data or model drift.
* **Retraining:** Once drift is detected, an automated trigger (GitHub Actions/Airflow) initiates a retraining pipeline with new labeled data.

**Q3: Scaling (5 to 100+ Cameras)**
* **Database:** Migrate from SQLite to a distributed database like PostgreSQL or MongoDB.
* **Processing:** Use a distributed task queue (Celery/Redis) to handle metric computations asynchronously.
* **Deployment:** Deploy the application on a Kubernetes cluster to handle horizontal scaling of the API.

---

### How to Run Locally (Section 6)
1. Install dependencies: `pip install -r requirements.txt`
2. Seed the database: `python -m backend.seed`
3. Run the backend: `python -m uvicorn backend.main:app --reload`
4. Open `frontend/dashboard.html` in your browser.