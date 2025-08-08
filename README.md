# Real-Time Cryptocurrency Price Tracker using Kafka 🪙⚡

This project demonstrates a real-time data pipeline that fetches live cryptocurrency prices using the CoinGecko API and streams them using Apache Kafka. The pipeline consists of a **Python-based producer**, a **Kafka broker**, and a **Python-based consumer**, all containerized and orchestrated using Docker Compose.

---

## Project Structure

```
.
├── docker-compose.yml
├── requirements.txt
├── README.md
├── producer/
│   ├── crypto_producer.py
│   └── Dockerfile
└── consumers/
    ├── crypto_consumer.py
    └── Dockerfile
```

---

## Services Overview

### Zookeeper
Manages Kafka’s distributed coordination.

### Kafka
Handles the streaming data pipeline and messaging between producer and consumer.

### Producer
Fetches live cryptocurrency data every 5 seconds from [CoinGecko](https://www.coingecko.com/en/api) and publishes it to the `crypto-prices` Kafka topic.

### Consumer
Subscribes to the `crypto-prices` topic and logs received messages to the console.

---

## Updates Made to the Project

### 1. Containerization
- Added **Dockerfiles** for both producer and consumer.
- Included a **shared `requirements.txt`** for dependencies.

### 2. Kafka Health Check
- Implemented a `healthcheck` for Kafka in `docker-compose.yml`.
- Ensured `producer` and `consumer` services **wait** for Kafka to be healthy before starting using `depends_on` with `condition: service_healthy`.

### 3. Code Improvements
- Producer sends a JSON-formatted message for each coin.
- Consumer decodes and logs messages using a proper Kafka deserializer.

---

## How to Run the Project

### Step-by-step:

```bash
# Clean and rebuild everything
docker-compose down --volumes --remove-orphans
docker-compose up --build
```

### View Logs:

```bash
# View producer logs
docker logs -f kafka-project-producer-1

# View consumer logs
docker logs -f kafka-project-crypto_consumer-1
```

> Replace container names with your actual ones if different.

---

## requirements.txt

```txt
kafka-python
requests
```

---


## Troubleshooting

- If you see `NoBrokersAvailable`, ensure Kafka has fully started. The health check setup should already prevent this.
- Use `docker ps` to check container status.
- Use `docker-compose logs` for full service logs.

---

## Branch Notes (GitHub Behavior)

- Each branch has its own version of the `README.md`.
- If you push these changes to a new branch (e.g., `kafka-refactor`), GitHub will show the **updated README only on that branch**.
- To reflect the new version in your default branch, merge the changes using a pull request.

---

## Credits

- [CoinGecko API](https://www.coingecko.com/en/api)
- [Kafka-Python](https://github.com/dpkp/kafka-python)
- [Confluent Kafka Docker Images](https://hub.docker.com/r/confluentinc/cp-kafka)

---

## License

MIT License
