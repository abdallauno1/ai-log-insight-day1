# ai-log-insight

AI-powered log analysis playground built step by step with a DevOps and software engineering mindset.

This project aims to ingest application logs, expose them through APIs, and progressively evolve into an AI-assisted system capable of answering incident and observability questions using natural language.

---

## Day 1 – Foundation Setup

Day 1 focuses on setting up a clean, modular foundation and validating end-to-end communication between services.

At this stage, the system:
- ingests sample application logs
- exposes a backend API
- provides a minimal dashboard to verify connectivity
- runs fully containerised using Docker Compose

No persistence or AI logic is implemented yet.

---

## Architecture – Day 1

![ai-log-insight Day 1 Architecture](./ai-log-insight-day1-diagram.png)

### Components

- **Ingestion Service**
  - Python-based service
  - Sends sample JSON logs to the API
  - Simulates log producers (microservices, applications)

- **API Service**
  - Built with FastAPI
  - Exposes:
    - `GET /health` for service health checks
    - `POST /logs` for log ingestion
  - Currently prints received logs to stdout (no storage yet)

- **Dashboard**
  - Minimal static UI served by Nginx
  - Calls the API `/health` endpoint
  - Used to validate end-to-end connectivity

---

## Tech Stack (Day 1)

- Python 3.11
- FastAPI + Uvicorn
- Requests (ingestion service)
- Nginx (static dashboard)
- Docker
- Docker Compose

---

## Repository Structure


ai-log-insight/
│
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── ingestion-service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── dashboard/
│   ├── index.html
│   └── Dockerfile
│
├── docker-compose.yml
├── README.md
└── ai-log-insight-day1-diagram.png


---

## How to Run

Make sure Docker and Docker Compose are installed.

```bash
docker-compose up --build


Services
	•	API:
http://localhost:8000/health
	•	Dashboard:
http://localhost:8080

What to Expect
	•	The ingestion service sends sample logs to the API at startup
	•	The API prints received logs in its container logs
	•	The dashboard successfully retrieves the API health status

⸻

Current Limitations (Day 1)
	•	Logs are not persisted
	•	No querying or filtering
	•	No AI or embeddings
	•	Dashboard is read-only and minimal

These limitations are intentional and will be addressed incrementally.

⸻

Next Steps

Planned roadmap:
	•	Day 2
	•	Persist logs (SQLite or Elasticsearch)
	•	Basic filtering by level and service
	•	Day 3
	•	Vector embeddings (FAISS)
	•	Semantic log search
	•	Day 4
	•	Natural language queries (RAG)
	•	Incident and root-cause insights
	•	Day 5+
	•	Advanced dashboard
	•	Security, rate limiting, and observability

⸻

Author

Abdalla Mady
Software Developer & DevOps Engineer