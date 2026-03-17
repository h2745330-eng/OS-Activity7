import threading
import time
import random

def process1():
    print("H", end="")
    time.sleep(random.uniform(0.01, 0.1))
    print("E", end="")

def process2():
    print("L", end="")

def process3():
    print("O", end="")

threads = []

# simulate random execution
for _ in range(5):
    t1 = threading.Thread(target=process1)
    t2 = threading.Thread(target=process2)
    t3 = threading.Thread(target=process3)

    threads.extend([t1, t2, t3])

# shuffle execution order
random.shuffle(threads)

for t in threads:
    t.start()

for t in threads:
    t.join()

print("\n\nOutput is random (problem)")