from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(bootstrap_servers='localhost:9092')

print("Producteur démarré → envoi de données simulées toutes les secondes...")
for i in range(999999):
    data = {
        "sensor_id": f"S{random.randint(1, 25)}",
        "value": round(random.uniform(0, 100), 2),
        "timestamp": time.time()
    }
    producer.send('smart-home-topic', json.dumps(data).encode())
    print(f"Envoi → {data}")
    time.sleep(1)  # 1 message par seconde
