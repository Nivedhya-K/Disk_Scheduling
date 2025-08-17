# disk_scheduler_sim/main.py

from algorithms.fcfs import fcfs
from algorithms.sstf import sstf
from algorithms.scan import scan
from algorithms.look import look
from algorithms.cscan import cscan
from utils import plot_results, generate_requests

initial_head = 50
requests = [82, 170, 43, 140, 24, 16, 190]  # or use generate_requests(8, 0, 199)
direction = "right"

results = {
    "FCFS": fcfs(initial_head, requests),
    "SSTF": sstf(initial_head, requests),
    "SCAN": scan(initial_head, requests, direction),
    "LOOK": look(initial_head, requests, direction),
    "C-SCAN": cscan(initial_head, requests, direction),
}

for algo, (order, movement) in results.items():
    print(f"{algo}: Order: {order}, Total Movement: {movement}")

plot_results(results)
