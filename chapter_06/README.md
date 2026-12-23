# Chapter 6: Distributed Computing — Combined Implementation

This module brings together the distributed communication patterns from **Chapter 6** of *Python Parallel Programming Cookbook (Second Edition)*: **Celery**, **Pyro4**, and **Sockets**.

## Techniques & Components Covered
- **Sockets (`socket/`):** TCP task dispatch (`addTask` / `addTask_main`), client/server messaging (`client.py`, `client2.py`, `server.py`, `server2.py`), and file transfer (`mytext.txt` -> `received.txt`).
- **Celery (`Celery/`):** Asynchronous distributed task definitions (`addTask.py`) and dispatchers (`addTask_main.py`).
- **Pyro4 (`Pyro4/`):** Remote object invocation across First and Second examples.

## How to Run
```bash
python implementation.py