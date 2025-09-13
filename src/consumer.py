import time
from kafka import KafkaConsumer

# Intentional bug: wrong topic name and missing error handling
consumer = KafkaConsumer('missing_topic', bootstrap_servers=['localhost:9092'], group_id='test-group')

for message in consumer:
    print(f"Received: {message.value.decode('utf-8')}")
    # Intentional bug: simulate lag
    time.sleep(5)
