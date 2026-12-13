from collections import deque

def read_start():
    print("Enter the starting board row by row (use 0 for the blank)")
    print("Example row: 1 2 3")

    while True:
        numbers = []
        for r in range(3):
            row = input(f"Row {r + 1}: ").split()
            numbers += row

        try:
            numbers = [int(x) for x in numbers]
        except ValueError:
            print("Only numbers please, try again\n")
            continue

        if sorted(numbers) != list(range(9)):
            print("You need each number from 0 to 8 exactly once, try again\n")
            continue

        return tuple(numbers)

start = read_start()

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def bfs(start):
    queue = deque([(start, [])])
    visited = {start}

    moves = [-3, 3, -1, 1]

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        zero = state.index(0)

        for move in moves:
            new_pos = zero + move

            if new_pos < 0 or new_pos >= 9:
                continue

            if move == -1 and zero % 3 == 0:
                continue
            if move == 1 and zero % 3 == 2:
                continue

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            new_state = tuple(new_state)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [state]))

    return None

solution = bfs(start)

if solution:
    for state in solution:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution")
