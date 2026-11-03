import threading
import time
from queue import Queue
import random

# ==========================================
# 1. Thread Definition & Naming Demonstration
# ==========================================
def worker_task(name):
    print(f"Thread {name} (ID: {threading.get_ident()}) started.")
    time.sleep(1)
    print(f"Thread {name} finished.")

def demo_thread_definition_and_naming():
    print("\n--- 1. Thread Definition & Naming Demo ---")
    t1 = threading.Thread(target=worker_task, args=("Worker-1",))
    t2 = threading.Thread(target=worker_task, args=("Worker-2",))
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    print("All basic threads completed.")


# ==========================================
# 2. Custom Thread Class Demonstration
# ==========================================
class MyCustomThread(threading.Thread):
    def __init__(self, thread_id, name):
        super().__init__()
        self.thread_id = thread_id
        self.name = name

    def run(self):
        print(f"Custom Thread {self.name} with ID {self.thread_id} is running.")
        time.sleep(1)

def demo_custom_thread_class():
    print("\n--- 2. Custom Thread Class Demo ---")
    thread1 = MyCustomThread(1, "Alpha")
    thread2 = MyCustomThread(2, "Beta")
    
    thread1.start()
    thread2.start()
    
    thread1.join()
    thread2.join()


# ==========================================
# 3. Thread Synchronization with Lock & RLock
# ==========================================
shared_counter = 0
lock = threading.Lock()
rlock = threading.RLock()

def increment_with_lock():
    global shared_counter
    with lock:
        current = shared_counter
        time.sleep(0.1)
        shared_counter = current + 1

def demo_lock_and_rlock():
    print("\n--- 3. Lock & RLock Demo ---")
    threads = []
    for _ in range(5):
        t = threading.Thread(target=increment_with_lock)
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
    print(f"Final Shared Counter Value (with Lock): {shared_counter}")


# ==========================================
# 4. Semaphore Demonstration
# ==========================================
semaphore = threading.Semaphore(2) # Allow only 2 threads at a time

def restricted_access_task(thread_num):
    with semaphore:
        print(f"Semaphore Thread {thread_num} acquired access.")
        time.sleep(1)
        print(f"Semaphore Thread {thread_num} releasing access.")

def demo_semaphore():
    print("\n--- 4. Semaphore Demo ---")
    threads = []
    for i in range(4):
        t = threading.Thread(target=restricted_access_task, args=(i,))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()


# ==========================================
# 5. Barrier Demonstration
# ==========================================
barrier = threading.Barrier(3) # Wait for 3 threads

def barrier_task(name):
    print(f"Thread {name} is waiting at the barrier.")
    barrier.wait()
    print(f"Thread {name} passed the barrier!")

def demo_barrier():
    print("\n--- 5. Barrier Demo ---")
    threads = [
        threading.Thread(target=barrier_task, args=("B1",)),
        threading.Thread(target=barrier_task, args=("B2",)),
        threading.Thread(target=barrier_task, args=("B3",))
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


# ==========================================
# 6. Condition & Event Demonstration
# ==========================================
condition = threading.Condition()
event = threading.Event()

def event_waiter():
    print("Event waiter is waiting for the event to be set...")
    event.wait()
    print("Event is set! Proceeding further.")

def demo_event_and_condition():
    print("\n--- 6. Event Demo ---")
    t = threading.Thread(target=event_waiter)
    t.start()
    time.sleep(1)
    print("Main thread is setting the event...")
    event.set()
    t.join()


# ==========================================
# 7. Threading with Queue Demonstration
# ==========================================
def producer(q):
    for i in range(3):
        item = f"Data-{i}"
        q.put(item)
        print(f"Producer put {item} into queue.")
        time.sleep(0.5)

def consumer(q):
    while not q.empty():
        item = q.get()
        print(f"Consumer processed {item} from queue.")
        q.task_done()
        time.sleep(0.5)

def demo_threading_with_queue():
    print("\n--- 7. Threading with Queue Demo ---")
    q = Queue()
    t_prod = threading.Thread(target=producer, args=(q,))
    t_cons = threading.Thread(target=consumer, args=(q,))
    
    t_prod.start()
    t_prod.join()
    
    t_cons.start()
    t_cons.join()


# ==========================================
# Main Driver Execution
# ==========================================
if __name__ == "__main__":
    print("=== STARTING CHAPTER 2 COMPREHENSIVE IMPLEMENTATION ===")
    demo_thread_definition_and_naming()
    demo_custom_thread_class()
    demo_lock_and_rlock()
    demo_semaphore()
    demo_barrier()
    demo_event_and_condition()
    demo_threading_with_queue()
    print("\n=== ALL CHAPTER 2 TECHNIQUES EXECUTED SUCCESSFULLY ===")