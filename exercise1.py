import threading
import time
import random

buffer = []
BUFFER_SIZE = 100

def producer(id):
    global buffer
    while True:
        p1 = f"P{id}-A"
        p2 = f"P{id}-B"

        # No checking (problem!)
        buffer.append(p1)
        print(f"Producer {id} added {p1}")

        buffer.append(p2)
        print(f"Producer {id} added {p2}")

        time.sleep(random.uniform(0.1, 0.5))

def consumer():
    global buffer
    while True:
        if len(buffer) >= 2:
            p1 = buffer.pop(0)
            p2 = buffer.pop(0)
            print(f"Consumed: {p1}, {p2}")
        else:
            print("Buffer empty or broken condition")

        time.sleep(0.3)

# Run threads
for i in range(3):
    threading.Thread(target=producer, args=(i,), daemon=True).start()

threading.Thread(target=consumer, daemon=True).start()

time.sleep(5)