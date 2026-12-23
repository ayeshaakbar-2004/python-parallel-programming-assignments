import json
import os
import socket
import tempfile
import threading
import time
from typing import Any, Dict, Tuple

HOST = "127.0.0.1"


# ==========================================
# 1. Socket: Task Dispatch (addTask style)
# ==========================================
def run_task_server(port: int, ready_event: threading.Event, stop_event: threading.Event) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, port))
        srv.listen(5)
        srv.settimeout(0.2)
        ready_event.set()

        while not stop_event.is_set():
            try:
                conn, _ = srv.accept()
            except socket.timeout:
                continue

            with conn:
                raw = conn.recv(4096)
                if not raw:
                    continue
                payload = json.loads(raw.decode("utf-8"))
                a = payload.get("a", 0)
                b = payload.get("b", 0)
                result = {"task": "addTask", "result": a + b}
                conn.sendall(json.dumps(result).encode("utf-8"))


def demo_socket_add_task() -> None:
    print("\n--- 1. Socket Task Dispatch (addTask) ---")
    port = 50601
    ready = threading.Event()
    stop = threading.Event()

    srv_thread = threading.Thread(target=run_task_server, args=(port, ready, stop), daemon=True)
    srv_thread.start()
    ready.wait(timeout=2.0)

    pairs: list[Tuple[int, int]] = [(10, 25), (100, 250), (7, 8)]
    for a, b in pairs:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((HOST, port))
            client.sendall(json.dumps({"a": a, "b": b}).encode("utf-8"))
            response = json.loads(client.recv(4096).decode("utf-8"))
            print(f"[Socket-Task] {a} + {b} -> {response}")

    stop.set()
    srv_thread.join(timeout=1.0)


# ==========================================
# 2. Socket: Client/Server + File Transfer
# ==========================================
def run_file_server(port: int, output_path: str, ready_event: threading.Event) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, port))
        srv.listen(1)
        ready_event.set()

        conn, addr = srv.accept()
        with conn, open(output_path, "wb") as out_file:
            print(f"[Socket-File] Server accepted connection from {addr}")
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                out_file.write(chunk)


def demo_socket_file_transfer() -> None:
    print("\n--- 2. Socket File Transfer (mytext.txt -> received.txt) ---")
    port = 50602
    ready = threading.Event()

    with tempfile.TemporaryDirectory() as tmpdir:
        src_path = os.path.join(tmpdir, "mytext.txt")
        dst_path = os.path.join(tmpdir, "received.txt")

        with open(src_path, "w", encoding="utf-8") as f:
            f.write("Chapter 6 distributed socket transfer test.\nLine 2: parallel tasks.\n")

        srv_thread = threading.Thread(
            target=run_file_server, args=(port, dst_path, ready), daemon=True
        )
        srv_thread.start()
        ready.wait(timeout=2.0)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((HOST, port))
            with open(src_path, "rb") as f:
                client.sendfile(f)

        srv_thread.join(timeout=2.0)
        with open(dst_path, "r", encoding="utf-8") as f:
            received = f.read()
        print(f"[Socket-File] Received {len(received)} bytes successfully.")


# ==========================================
# 3. Celery & Pyro4 Integration Checks
# ==========================================
def demo_celery_and_pyro4_status() -> None:
    print("\n--- 3. Celery & Pyro4 Availability ---")
    try:
        import celery  # noqa: F401
        print(f"[Celery] Installed (version {celery.__version__}). Start worker with addTask.py.")
    except ImportError:
        print("[Celery] Not installed in this environment (optional for standalone run).")

    try:
        import Pyro4  # noqa: F401
        print(f"[Pyro4] Installed (version {Pyro4.__version__}). Run First/Second Example daemons.")
    except ImportError:
        print("[Pyro4] Not installed in this environment (optional for standalone run).")


def main() -> None:
    print("=== STARTING CHAPTER 6 DISTRIBUTED COMPUTING IMPLEMENTATION ===")
    demo_socket_add_task()
    demo_socket_file_transfer()
    demo_celery_and_pyro4_status()
    time.sleep(0.1)
    print("\n=== CHAPTER 6 IMPLEMENTATION FINISHED ===")


if __name__ == "__main__":
    main()