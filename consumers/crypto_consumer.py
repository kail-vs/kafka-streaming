from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'crypto-prices',
    bootstrap_servers='kafka:9092',
    group_id='crypto-consumer-group',
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

for msg in consumer:
    print(f"[CryptoConsumer] Received: {msg.value}")
