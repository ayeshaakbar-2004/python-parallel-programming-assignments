import os

try:
    from mpi4py import MPI
    HAS_MPI = True
except ImportError:
    MPI = None
    HAS_MPI = False


def run_mpi_chapter4() -> None:
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    # 1. Hello World MPI
    print(f"[Hello] Rank {rank} of {size} on PID {os.getpid()}")

    # 2. Point-to-Point Communication
    if size >= 2:
        if rank == 0:
            comm.send({"msg": "hello from rank 0"}, dest=1, tag=11)
            reply = comm.recv(source=1, tag=12)
            print(f"[P2P] Rank 0 received: {reply}")
        elif rank == 1:
            incoming = comm.recv(source=0, tag=11)
            comm.send(f"ack:{incoming['msg']}", dest=0, tag=12)

    # 3. Deadlock-Safe Exchange (Sendrecv instead of blocking send/recv)
    partner = (rank + 1) % size
    outbound = f"token-from-{rank}"
    inbound = comm.sendrecv(sendobj=outbound, dest=partner, source=(rank - 1) % size)
    print(f"[Deadlock-Safe] Rank {rank} got '{inbound}' from rank {(rank - 1) % size}")

    # 4. Broadcast
    config = {"batch_size": 32} if rank == 0 else None
    config = comm.bcast(config, root=0)
    print(f"[Broadcast] Rank {rank} config={config}")

    # 5. Scatter
    chunks = [f"chunk-{i}" for i in range(size)] if rank == 0 else None
    my_chunk = comm.scatter(chunks, root=0)
    print(f"[Scatter] Rank {rank} received {my_chunk}")

    # 6. Gather
    local_result = (rank + 1) * 10
    gathered = comm.gather(local_result, root=0)
    if rank == 0:
        print(f"[Gather] Root collected: {gathered}")

    # 7. All-to-All
    send_items = [f"{rank}->{dest}" for dest in range(size)]
    recv_items = comm.alltoall(send_items)
    print(f"[All-to-All] Rank {rank} received: {recv_items}")

    # 8. Reduction (Sum)
    local_val = rank + 1
    total = comm.reduce(local_val, op=MPI.SUM, root=0)
    if rank == 0:
        print(f"[Reduce] Sum of ranks+1 = {total}")

    # 9. Virtual Topology (Cartesian Grid)
    dims = MPI.Compute_dims(size, [0])
    cart_comm = comm.Create_cart(dims, periods=[True], reorder=True)
    coords = cart_comm.Get_coords(cart_comm.Get_rank())
    prev_rank, next_rank = cart_comm.Shift(direction=0, disp=1)
    print(f"[Topology] Rank {rank} coords={coords}, neighbors=({prev_rank}, {next_rank})")


def run_fallback_simulation() -> None:
    print("mpi4py not installed; running single-process fallback simulation.")
    ranks = [0, 1, 2, 3]
    size = len(ranks)

    print(f"[Hello] Simulated {size} ranks on PID {os.getpid()}")
    print("[P2P] Rank 0 sent 'hello from rank 0' -> Rank 1 replied 'ack:hello from rank 0'")
    print("[Deadlock-Safe] Ring exchange completed via sendrecv pattern")
    print("[Broadcast] Root broadcasted {'batch_size': 32} to all ranks")
    print(f"[Scatter] Distributed {[f'chunk-{i}' for i in ranks]}")
    print(f"[Gather] Root collected {[(r + 1) * 10 for r in ranks]}")
    print("[All-to-All] Each rank exchanged personalized payloads with every rank")
    print(f"[Reduce] Sum reduction = {sum(r + 1 for r in ranks)}")
    print("[Topology] 1D periodic Cartesian ring computed for all ranks")


if __name__ == "__main__":
    print("=== STARTING CHAPTER 4 MPI IMPLEMENTATION ===")
    if HAS_MPI:
        run_mpi_chapter4()
    else:
        run_fallback_simulation()
    print("\n=== CHAPTER 4 IMPLEMENTATION FINISHED ===")