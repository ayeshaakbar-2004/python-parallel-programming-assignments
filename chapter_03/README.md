# Chapter 3: Process-Based Parallelism — Combined Implementation

This script combines the multiprocessing techniques covered in **Chapter 3** of *Python Parallel Programming Cookbook (Second Edition)* into a single runnable file.

## Techniques Implemented
1. **Spawning Processes:** Creating child processes with `multiprocessing.Process`.
2. **Naming Processes:** Assigning custom names and inspecting PIDs via `current_process()`.
3. **Custom Process Subclass:** Extending `multiprocessing.Process` and overriding `run()`.
4. **Background Processes:** Comparing `daemon=True` and non-daemon worker lifecycles.
5. **Process Barrier:** Synchronizing multiple processes at a shared checkpoint with `multiprocessing.Barrier`.
6. **Process Pool:** Parallel data mapping with `multiprocessing.Pool`.
7. **Terminating Processes:** Stopping long-running child processes with `terminate()` and checking `exitcode`.
8. **Inter-Process Communication (IPC):** Passing messages with `Pipe`, producer-consumer streams with `Queue`, and shared attributes via `Manager().Namespace()`.

## How to Run
```bash
python implementation.py