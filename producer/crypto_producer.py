# producer.py — Real Data from CoinGecko API
import requests
import json
import time
from kafka import KafkaProducer

# Kafka producer setup
producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# List of cryptocurrencies to track
coins = ['bitcoin', 'ethereum', 'solana', 'cardano', 'dogecoin']

# Infinite loop to fetch data
while True:
    try:
        # Request market data from CoinGecko
        response = requests.get(
            'https://api.coingecko.com/api/v3/simple/price',
            params={
                'ids': ','.join(coins),
                'vs_currencies': 'usd',
                'include_market_cap': 'true',
                'include_24hr_vol': 'true'
            }
        )
        data = response.json()

        # Send each coin’s data as a separate Kafka message
        for coin, info in data.items():
            message = {
                'coin': coin,
                'price_usd': info.get('usd'),
                'market_cap': info.get('usd_market_cap'),
                '24h_volume': info.get('usd_24h_vol')
            }
            producer.send('crypto-prices', value=message)
            print(f"Produced: {message}")

    except Exception as e:
        print(f"[Error] {e}")

    time.sleep(5)  # wait 5 seconds before next fetch
