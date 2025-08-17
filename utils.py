import matplotlib.pyplot as plt
import random

def plot_results(results):
    algorithms = list(results.keys())
    movements = [results[algo][1] for algo in algorithms]
    plt.figure(figsize=(10, 6))
    plt.bar(algorithms, movements, color="skyblue")
    plt.title("Disk Scheduling Algorithms - Total Head Movement")
    plt.xlabel("Algorithm")
    plt.ylabel("Total Head Movement")
    for i, value in enumerate(movements):
        plt.text(i, value + 2, str(value), ha='center')
    plt.tight_layout()
    plt.show()

def generate_requests(n=8, low=0, high=199):
    return random.sample(range(low, high), n)