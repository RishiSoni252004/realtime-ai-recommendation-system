# Real-Time AI-Powered Recommendation System

A complete cloud engineering project simulating a real-time recommendation system (like Netflix/Amazon) using Kafka, FastAPI, Streamlit, Scikit-learn, MongoDB, and Redis.

## Architecture Data Flow
1. User interacts (views, clicks, purchases) via the Streamlit Dashboard.
2. The Streamlit app sends a `POST /event` to the FastAPI backend.
3. The API pushes the event to an Apache Kafka topic (`user_activity_stream`) and logs it to MongoDB.
4. A Python worker (`recommendation_engine`) continuously consumes from the Kafka topic.
5. The recommendation engine updates the user-item interaction matrix, calculates a hybrid recommendation score (Collaborative Filtering + Content-Based Cosine Similarity), and saves the top 5 recommendations to Redis.
6. The Streamlit dashboard fetches the latest recommendations from Redis via `GET /recommendations/{user_id}` and updates the UI real-time.

## Local Deployment Instructions

### Prerequisites
- Docker and Docker Compose installed.

### Run Locally
From the root of the project, execute:
```bash
docker-compose up -d --build
```

### Accessing the System
1. **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
2. **Dashboard**: [http://localhost:8501](http://localhost:8501)

*Note: The `data_generator` container will automatically run to seed MongoDB with users, items, and historical interactions upon the first start.*

---

## Cloud Deployment Instructions

### Google Cloud Platform (GCP)
1. Provide a VM Instance (e.g., e2-standard-4) on Compute Engine.
2. SSH into the instance and install Docker and Docker-Compose.
3. Clone the repository to the VM.
4. Run `docker-compose up -d --build`.
5. Ensure the VM's Network Firewall rules allow incoming traffic on ports `8000` (API) and `8501` (Dashboard).
6. Access the dashboard using the VM's External IP: `http://<EXTERNAL_IP>:8501`.

### Amazon Web Services (AWS)
1. Launch an EC2 Instance (e.g., t3.large or larger due to Kafka memory requirement) using Amazon Linux or Ubuntu.
2. SSH into the EC2 instance and install Docker and Docker-Compose.
3. Clone the repository to the EC2 instance.
4. Run `docker-compose up -d --build`.
5. Open the Security Group attached to the EC2 instance and add Inbound Rules for Custom TCP on ports `8000` and `8501` from anywhere (`0.0.0.0/0`).
6. Access the dashboard via the EC2 Public IPv4 DNS or IP: `http://<PUBLIC_IP>:8501`.

**Managed Scalable Alternative (AWS or GCP)**:
- Deploy Kafka using Confluent Cloud, AWS MSK, or Google Cloud Pub/Sub equivalent.
- Deploy the API to AWS ECS (Fargate) or GCP Cloud Run.
- Replace the local Redis with AWS ElastiCache / GCP MemoryStore.
- Replace the local MongoDB with MongoDB Atlas.
- Containerize the `recommendation_engine` worker to run continuously in AWS ECS or GKE.
