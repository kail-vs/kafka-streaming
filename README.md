## Kafka Ride Sharing Simulation

A Kafka-based ride-sharing simulation project demonstrating real-time data streaming, consumer coordination, and topic partitioning using **Apache Kafka** with **Docker**.

This project mimics a simplified Uber-like system where ride requests are produced and multiple types of consumers handle different responsibilities (e.g., matching, dispatching, geo-tracking).

---

## Features

- Kafka-powered event-driven simulation
- Dockerized setup using `docker-compose`
- Multiple Kafka topics (`ride-requested`, `ride-accepted`, `geo-location`)
- Separate consumers for each topic
- Load balancing with **consumer groups** and **partitions**
- Kafka UI for visualizing messages and topic status

---

## Project Structure

```
kafka-project/
│
├── docker-compose.yml
├── producer/
│   ├── producer.py
│   └── Dockerfile
│
├── consumers/
│   ├── consumer_matcher.py
│   ├── consumer_dispatcher.py
│   ├── consumer_geo.py
│   └── Dockerfile
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

- **Apache Kafka**
- **Kafka-Python** (Python Kafka client)
- **Docker + Docker Compose**
- **Kafka UI** (browser-based tool for monitoring Kafka clusters)

---

## Kafka Components Breakdown

| Component      | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| **Producer**   | Simulates ride-related events and sends them to Kafka topics               |
| **Consumers**  | Listen to Kafka topics and process data (e.g., matching, dispatching, geo) |
| **Topics**     | Kafka channels: `ride-requested`, `ride-accepted`, `geo-location`          |
| **Partitions** | Enable parallelism and scaling across consumer group instances             |
| **Consumer Groups** | Ensure load is balanced across multiple instances of a consumer script   |

---

## Setup & Running the Project

### 1. Prerequisites

- Docker & Docker Compose installed
- Git installed
- VS Code (optional, but useful)

### 2. Clone the Repo

```bash
git clone https://github.com/your-username/kafka-project.git
cd kafka-project
```

### 3. Start All Services

```bash
docker-compose up --build
```

> This will start Zookeeper, Kafka, the producer, and all consumers.

---

## Topics & Consumers

| Topic Name       | Description                 | Consumed By              |
|------------------|-----------------------------|--------------------------|
| `ride-requested` | Simulated user ride request | `consumer_matcher.py`    |
| `ride-accepted`  | Ride accepted by driver     | `consumer_dispatcher.py` |
| `geo-location`   | GPS updates for ride        | `consumer_geo.py`        |

---

## Kafka UI

Kafka UI is accessible at:

```
http://localhost:8080
```

It lets you monitor:

- Topics and their partitions
- Number of consumers and consumer groups
- Message data per topic

---

## Scaling Consumers with Partitions

Simulate load balancing by:

- Creating **multiple partitions** for a topic
- Running multiple **consumer instances** within the same **consumer group**
- Kafka automatically distributes partition load among consumers

 Tested for `ride-requested` topic with 3 partitions and 2 matcher consumers.

---