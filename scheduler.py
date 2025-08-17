# scheduler.py

import time

class Scheduler:
    def __init__(self, time_slice=1.0):
        self.queue = []
        self.time_slice = time_slice
        self.current_index = 0
        self.logs = []
        self.simulation_done = False

    def add_thread(self, tcb):
        self.queue.append(tcb)

    def log(self, msg):
        self.logs.append(msg)

    def next_step(self):
        if self.simulation_done:
            return

        alive_threads = [t for t in self.queue if not t.completed]
        if not alive_threads:
            self.simulation_done = True
            self.log("[Main] Simulation complete.")
            return

        tcb = self.queue[self.current_index]
        if not tcb.completed:
            tcb.state = "RUNNING"
            self.log(f"[Scheduler] Switching to Thread-{tcb.tid}")
            tcb.run(logger=self.log)
            tcb.state = "READY"
            self.log(f"[Scheduler] Context switch complete.\n")
            time.sleep(self.time_slice)

        self.current_index = (self.current_index + 1) % len(self.queue)
        while self.queue[self.current_index].completed:
            self.current_index = (self.current_index + 1) % len(self.queue)
