# thread_sim.py

import time

def cpu_bound_task(name, count=3, logger=print):
    for i in range(count):
        logger(f"[{name}] Working... Step {i + 1}")
        time.sleep(0.1)

def io_bound_task(name, count=3, logger=print):
    for i in range(count):
        logger(f"[{name}] Waiting for I/O... Step {i + 1}")
        time.sleep(0.2)
