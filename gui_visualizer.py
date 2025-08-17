# gui_visualizer.py

import tkinter as tk
from scheduler import Scheduler
from tcb import TCB
from thread_sim import cpu_bound_task, io_bound_task

scheduler = None  # Global to retain state between button clicks

def run_simulation_setup():
    global scheduler
    scheduler = Scheduler(time_slice=1.0)

    t1 = TCB(tid=1, function=cpu_bound_task, args=("CPU-Thread-1",))
    t2 = TCB(tid=2, function=io_bound_task, args=("IO-Thread-2",))
    t3 = TCB(tid=3, function=cpu_bound_task, args=("CPU-Thread-3",))

    scheduler.add_thread(t1)
    scheduler.add_thread(t2)
    scheduler.add_thread(t3)

def run_next_step(log_widget):
    global scheduler
    if scheduler:
        scheduler.next_step()
        # Update GUI log
        log_widget.config(state=tk.NORMAL)
        log_widget.delete(1.0, tk.END)
        for line in scheduler.logs:
            log_widget.insert(tk.END, line + "\n")
        log_widget.config(state=tk.DISABLED)

def start_gui():
    window = tk.Tk()
    window.title("Manual Context Switching Simulator")
    window.geometry("800x600")

    title = tk.Label(window, text="Context Switching Simulator (Manual Mode)", font=("Arial", 20))
    title.pack(pady=10)

    log_output = tk.Text(window, wrap=tk.WORD, height=25, width=90, state=tk.DISABLED)
    log_output.pack(pady=10)

    setup_button = tk.Button(window, text="Start Simulation", font=("Arial", 12), command=lambda: [run_simulation_setup(), run_next_step(log_output)])
    setup_button.pack(pady=5)

    next_button = tk.Button(window, text="Next Context Switch", font=("Arial", 12), command=lambda: run_next_step(log_output))
    next_button.pack(pady=5)

    window.mainloop()
