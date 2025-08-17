def fcfs(initial_head, requests):
    order = requests[:]
    total_movement = sum(abs(order[i] - (initial_head if i == 0 else order[i-1])) for i in range(len(order)))
    return order, total_movement