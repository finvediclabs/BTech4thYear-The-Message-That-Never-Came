# The Message That Never Came

**Theme:** Kafka Streaming Bug

**Description:**
This project demonstrates common bugs in Kafka streaming, focusing on consumer lag and missing messages. It intentionally includes errors for educational purposes.

## Installation

1. Install Python 3.7+
2. Install Kafka and start a local broker on `localhost:9092`
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

Start the producer and consumer in separate terminals:

```powershell
python src/producer.py
python src/consumer.py
```

## Bugs Included

- **Wrong topic name:** Both scripts use `'missing_topic'`, which may not exist.
- **No error handling:** Connection and send failures are not caught.
- **Consumer lag:** The consumer sleeps for 5 seconds after each message, causing lag.
- **Producer missing flush:** Messages may not be sent immediately.

## How to Fix Bugs

1. **Create the topic:** Ensure `'missing_topic'` exists in Kafka.
2. **Add error handling:** Use try/except blocks around Kafka operations.
3. **Reduce consumer lag:** Remove or decrease the sleep in `consumer.py`.
4. **Flush producer:** Call `producer.flush()` after sending messages.

## Example Fixes

### Producer
```python
# ...existing code...
for i in range(10):
	producer.send('missing_topic', value=f"Message {i}".encode('utf-8'))
	print(f"Sent: Message {i}")
producer.flush()
```

### Consumer
```python
# ...existing code...
for message in consumer:
	print(f"Received: {message.value.decode('utf-8')}")
	# Remove or reduce sleep
```

### Error Handling
```python
try:
	# Kafka operations
except Exception as e:
	print(f"Error: {e}")
```
# BTech4thYear-The-Message-That-Never-Came