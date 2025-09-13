from kafka import KafkaProducer
import time

producer = KafkaProducer(bootstrap_servers=['localhost:9092'])

# Intentional bug: missing flush and error handling
for i in range(10):
    producer.send('missing_topic', value=f"Message {i}".encode('utf-8'))
    print(f"Sent: Message {i}")
    time.sleep(1)
