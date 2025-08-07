from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'ride-accepted',
    bootstrap_servers='kafka:9092',
    group_id='ride-dispatcher-group',
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

for msg in consumer:
    print("[Dispatcher] Received:", msg.value)
