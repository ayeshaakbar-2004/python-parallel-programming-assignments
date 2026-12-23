# Chapter 4: MPI-Based Parallelism — Combined Implementation

This script combines the MPI communication and topology patterns from **Chapter 4** of *Python Parallel Programming Cookbook (Second Edition)* into a single file.

## Techniques Implemented
1. **Hello World MPI:** Querying communicator rank, size, and process ID.
2. **Point-to-Point Communication:** Targeted `send` and `recv` between ranks.
3. **Deadlock Prevention:** Safe cyclic exchange using `sendrecv`.
4. **Broadcast (`bcast`):** Distributing data from root (`rank 0`) to all ranks.
5. **Scatter (`scatter`):** Partitioning a list from root across ranks.
6. **Gather (`gather`):** Collecting per-rank outputs back at root.
7. **All-to-All (`alltoall`):** Full rank-to-rank data exchange.
8. **Reduction (`reduce`):** Aggregating values across ranks with `MPI.SUM`.
9. **Virtual Topology:** Creating a Cartesian communicator and shifting neighbors.

## How to Run
With MPI installed:
```bash
mpiexec -n 4 python implementation.py