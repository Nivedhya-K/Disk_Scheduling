def scan(initial_head, requests, direction):
    requests = sorted(requests)
    head = initial_head
    order = []
    total_movement = 0
    if direction == "right":
        right = [r for r in requests if r >= head]
        left = [r for r in requests if r < head][::-1]
        order = right + [199] + left
    else:
        left = [r for r in requests if r <= head][::-1]
        right = [r for r in requests if r > head]
        order = left + [0] + right
    prev = head
    total_movement = sum(abs(order[i] - (head if i == 0 else order[i-1])) for i in range(len(order)))
    return order, total_movement