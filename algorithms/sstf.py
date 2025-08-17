def sstf(initial_head, requests):
    requests = requests[:]
    head = initial_head
    order = []
    total_movement = 0
    while requests:
        closest = min(requests, key=lambda r: abs(r - head))
        total_movement += abs(closest - head)
        order.append(closest)
        head = closest
        requests.remove(closest)
    return order, total_movement
