# Chapter 2: Python Parallel Programming - Combined Implementation

This project integrates all core concurrency and synchronization techniques taught in **Chapter 2** of the Python Parallel Programming Cookbook into a single, cohesive Python script.

## Techniques Implemented
1. **Thread Definition and Naming:** Creating basic threads and managing identifiers/names.
2. **Custom Thread Classes:** Inheriting from `threading.Thread` to build object-oriented threads.
3. **Locks & RLocks:** Synchronizing access to shared resources using Mutual Exclusion locks.
4. **Semaphores:** Restricting access to shared resources to a limited number of concurrent threads.
5. **Barriers:** Synchronizing multiple threads to wait until all of them reach a common checkpoint.
6. **Events & Conditions:** Signaling mechanisms for inter-thread communication.
7. **Queues:** Thread-safe producer-consumer workflow implementation.

## How to Run
Run the single implementation script from your terminal using Python:
```bash
python implementation.py