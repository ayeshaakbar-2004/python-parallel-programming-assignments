import concurrent.futures
import os
import platform
import shutil
import subprocess
import tempfile
import time
from typing import Dict, List

SAMPLE_DOCKERFILE = """FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "dockerize.py"]
"""


def compute_chunk_sum(chunk: List[int]) -> Dict[str, int]:
    time.sleep(0.05)
    return {
        "pid": os.getpid(),
        "count": len(chunk),
        "total": sum(chunk),
    }


def check_docker_environment() -> None:
    print("\n--- 1. Docker & Runtime Environment Check ---")
    print(f"[Host] OS={platform.system()} {platform.release()}, Python={platform.python_version()}")
    docker_path = shutil.which("docker")
    if not docker_path:
        print("[Docker] CLI not found in PATH (skipping live build/run).")
        return

    print(f"[Docker] CLI found at: {docker_path}")
    try:
        proc = subprocess.run(
            ["docker", "info"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0:
            print("[Docker] Daemon is running and ready for image builds.")
        else:
            print("[Docker] CLI installed, but daemon is not running/reachable.")
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"[Docker] Could not query daemon: {exc}")


def demo_container_artifacts_preview() -> None:
    print("\n--- 2. Containerization Artifacts Preview ---")
    with tempfile.TemporaryDirectory() as tmpdir:
        dockerfile_path = os.path.join(tmpdir, "Dockerfile")
        req_path = os.path.join(tmpdir, "requirements.txt")

        with open(dockerfile_path, "w", encoding="utf-8") as f:
            f.write(SAMPLE_DOCKERFILE)
        with open(req_path, "w", encoding="utf-8") as f:
            f.write("# Add chapter dependencies here (e.g., numpy, mpi4py, celery)\n")

        print(f"[Artifacts] Generated sample Dockerfile ({os.path.getsize(dockerfile_path)} bytes)")
        print(f"[Artifacts] Generated sample requirements.txt ({os.path.getsize(req_path)} bytes)")


def demo_containerized_workload() -> None:
    print("\n--- 3. Parallel Workload Simulation (Container Entrypoint) ---")
    chunks = [
        list(range(1, 101)),
        list(range(101, 201)),
        list(range(201, 301)),
        list(range(301, 401)),
    ]

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(compute_chunk_sum, chunks))

    grand_total = sum(item["total"] for item in results)
    for idx, item in enumerate(results, start=1):
        print(f"[Worker-{idx}] count={item['count']}, subtotal={item['total']}")
    print(f"[Result] Grand total across chunks = {grand_total}")


def main() -> None:
    print("=== STARTING CHAPTER 7 CONTAINERIZATION IMPLEMENTATION ===")
    check_docker_environment()
    demo_container_artifacts_preview()
    demo_containerized_workload()
    print("\n=== CHAPTER 7 IMPLEMENTATION FINISHED ===")


if __name__ == "__main__":
    main()