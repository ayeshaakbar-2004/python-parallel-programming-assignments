import multiprocessing
import os
import time


# ==========================================
# Top-Level Worker Functions (Windows-safe)
# ==========================================
def basic_worker(task_id: int) -> None:
    print(f"[Spawn] Task {task_id} running in PID {os.getpid()}")
    time.sleep(0.2)


def named_worker() -> None:
    proc = multiprocessing.current_process()
    print(f"[Named] Process name={proc.name}, PID={proc.pid}")
    time.sleep(0.2)


def background_worker(is_daemon: bool) -> None:
    proc = multiprocessing.current_process()
    mode = "daemon" if is_daemon else "non-daemon"
    print(f"[Background-{mode}] {proc.name} (PID {proc.pid}) started")
    time.sleep(0.4 if is_daemon else 0.2)
    print(f"[Background-{mode}] {proc.name} finished")


def barrier_worker(barrier: multiprocessing.Barrier, worker_id: int) -> None:
    print(f"[Barrier] Worker {worker_id} reaching checkpoint...")
    time.sleep(0.1 * worker_id)
    barrier.wait()
    print(f"[Barrier] Worker {worker_id} crossed checkpoint")


def square_func(x: int) -> int:
    return x * x


def long_running_worker() -> None:
    print(f"[Kill] Long-running process PID {os.getpid()} started")
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass


def pipe_worker(conn) -> None:
    msg = conn.recv()
    conn.send(f"Echo from child (PID {os.getpid()}): {msg.upper()}")
    conn.close()


def queue_producer(q: multiprocessing.Queue) -> None:
    for item in ["job-1", "job-2", "job-3"]:
        q.put(item)
        time.sleep(0.1)
    q.put(None)  # Sentinel to stop consumer


def queue_consumer(q: multiprocessing.Queue) -> None:
    while True:
        item = q.get()
        if item is None:
            break
        print(f"[Queue] Consumed {item} in PID {os.getpid()}")


def namespace_worker(ns, updates: int) -> None:
    # Note: Namespace is convenient for simple shared attributes; use Locks for strict counters
    ns.last_pid = os.getpid()
    ns.status = f"updated-{updates}"


# ==========================================
# Custom Process Subclass
# ==========================================
class CustomWorkerProcess(multiprocessing.Process):
    def __init__(self, label: str):
        super().__init__(name=f"Custom-{label}")
        self.label = label

    def run(self) -> None:
        print(f"[Subclass] {self.name} running (PID {os.getpid()}, label={self.label})")
        time.sleep(0.2)


# ==========================================
# Chapter 3 Demonstrations
# ==========================================
def demo_spawning_and_naming() -> None:
    print("\n--- 1. Spawning & Naming Processes ---")
    procs = [
        multiprocessing.Process(target=basic_worker, args=(1,)),
        multiprocessing.Process(target=named_worker, name="Worker-Alpha"),
        multiprocessing.Process(target=named_worker, name="Worker-Beta"),
    ]
    for p in procs:
        p.start()
    for p in procs:
        p.join()


def demo_subclass_process() -> None:
    print("\n--- 2. Process in Subclass ---")
    p = CustomWorkerProcess("Chapter03")
    p.start()
    p.join()


def demo_background_processes() -> None:
    print("\n--- 3. Background Processes (Daemon vs Non-Daemon) ---")
    daemon_p = multiprocessing.Process(
        target=background_worker, args=(True,), name="Daemon-Worker", daemon=True
    )
    nondaemon_p = multiprocessing.Process(
        target=background_worker, args=(False,), name="NonDaemon-Worker", daemon=False
    )

    daemon_p.start()
    nondaemon_p.start()

    nondaemon_p.join()
    daemon_p.join(timeout=0.6)
    if daemon_p.is_alive():
        daemon_p.terminate()
        daemon_p.join()


def demo_barrier() -> None:
    print("\n--- 4. Process Barrier ---")
    parties = 3
    barrier = multiprocessing.Barrier(parties)
    workers = [
        multiprocessing.Process(target=barrier_worker, args=(barrier, i))
        for i in range(parties)
    ]
    for w in workers:
        w.start()
    for w in workers:
        w.join()


def demo_pool() -> None:
    print("\n--- 5. Process Pool ---")
    with multiprocessing.Pool(processes=3) as pool:
        results = pool.map(square_func, [1, 2, 3, 4, 5, 6])
    print(f"[Pool] Squares: {results}")


def demo_killing_process() -> None:
    print("\n--- 6. Killing / Terminating a Process ---")
    p = multiprocessing.Process(target=long_running_worker)
    p.start()
    time.sleep(0.3)
    print(f"[Kill] Terminating PID {p.pid}...")
    p.terminate()
    p.join()
    print(f"[Kill] Exit code after terminate: {p.exitcode}")


def demo_pipe_and_queue() -> None:
    print("\n--- 7. IPC: Pipe & Queue ---")
    parent_conn, child_conn = multiprocessing.Pipe()
    pipe_proc = multiprocessing.Process(target=pipe_worker, args=(child_conn,))
    pipe_proc.start()
    parent_conn.send("hello chapter 3")
    print(f"[Pipe] {parent_conn.recv()}")
    pipe_proc.join()

    q = multiprocessing.Queue()
    prod = multiprocessing.Process(target=queue_producer, args=(q,))
    cons = multiprocessing.Process(target=queue_consumer, args=(q,))
    prod.start()
    cons.start()
    prod.join()
    cons.join()


def demo_namespace() -> None:
    print("\n--- 8. Manager Namespace ---")
    with multiprocessing.Manager() as manager:
        ns = manager.Namespace()
        ns.status = "init"
        p = multiprocessing.Process(target=namespace_worker, args=(ns, 1))
        p.start()
        p.join()
        print(f"[Namespace] status={ns.status}, last_pid={ns.last_pid}")


if __name__ == "__main__":
    print("=== STARTING CHAPTER 3 MULTIPROCESSING IMPLEMENTATION ===")
    demo_spawning_and_naming()
    demo_subclass_process()
    demo_background_processes()
    demo_barrier()
    demo_pool()
    demo_killing_process()
    demo_pipe_and_queue()
    demo_namespace()
    print("\n=== ALL CHAPTER 3 TECHNIQUES EXECUTED SUCCESSFULLY ===")