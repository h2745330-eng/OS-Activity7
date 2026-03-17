import threading
import time
import random

buffer = []
BUFFER_SIZE = 100

# Semaphores
empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Semaphore(1)

def producer(id):
    global buffer
    while True:
        p1 = f"P{id}-A"
        p2 = f"P{id}-B"

        # Need 2 spaces
        empty.acquire()
        empty.acquire()

        mutex.acquire()
        buffer.append(p1)
        buffer.append(p2)
        print(f"Producer {id} added pair ({p1}, {p2})")
        mutex.release()

        full.release()
        full.release()

        time.sleep(random.uniform(0.1, 0.5))

def consumer():
    global buffer
    while True:
        # Need 2 items
        full.acquire()
        full.acquire()

        mutex.acquire()
        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        print(f"Consumed pair: ({p1}, {p2})")
        mutex.release()

        empty.release()
        empty.release()

        time.sleep(0.3)

# Run threads
for i in range(3):
    threading.Thread(target=producer, args=(i,), daemon=True).start()

threading.Thread(target=consumer, daemon=True).start()

time.sleep(5)