# tcb.py

class TCB:
    def __init__(self, tid, function, args=()):
        self.tid = tid
        self.function = function
        self.args = args
        self.state = "READY"
        self.registers = {"PC": 0, "SP": 1000}
        self.completed = False

    def run(self, logger=print):
        logger(f"[TCB] Thread-{self.tid} starting...")
        self.function(*self.args, logger=logger)
        self.completed = True
        self.state = "TERMINATED"
