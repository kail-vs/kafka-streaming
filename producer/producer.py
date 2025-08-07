# multi_producer.py
from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

ride_ids = [f"ride-{i}" for i in range(1, 6)]
locations = ["A", "B", "C", "D"]

while True:
    ride_request = {
        "ride_id": random.choice(ride_ids),
        "pickup": random.choice(locations),
        "drop": random.choice(locations)
    }
    producer.send("ride-requested", value=ride_request)
    print("Produced ride-requested:", ride_request)

    ride_accept = {
        "ride_id": ride_request["ride_id"],
        "driver_id": f"driver-{random.randint(1, 10)}"
    }
    producer.send("ride-accepted", value=ride_accept)
    print("Produced ride-accepted:", ride_accept)

    geo = {
        "ride_id": ride_request["ride_id"],
        "lat": round(random.uniform(-90, 90), 6),
        "lon": round(random.uniform(-180, 180), 6)
    }
    producer.send("geo-location", value=geo)
    print("Produced geo-location:", geo)

    time.sleep(2)
