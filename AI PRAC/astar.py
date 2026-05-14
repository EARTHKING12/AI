import heapq

# Goal State
goal_state = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# Function to print puzzle properly
def print_board(state):
    print("+---+---+---+")
    for row in state:
        print("|", end="")
        for val in row:
            if val == 0:
                print("   |", end="")
            else:
                print(f" {val} |", end="")
        print()
        print("+---+---+---+")

# Heuristic Function (Manhattan Distance)
def heuristic(state):
    distance = 0

    for i in range(3):
        for j in range(3):
            value = state[i][j]

            if value != 0:
                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3

                distance += abs(i - goal_x) + abs(j - goal_y)

    return distance

# Find blank space
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Generate next states
def generate_moves(state):
    moves = []

    x, y = find_blank(state)

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]

            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]

            moves.append(new_state)

    return moves

# Convert state into tuple
def state_to_tuple(state):
    return tuple(tuple(row) for row in state)

# A* Algorithm
def a_star(initial_state):

    pq = []

    g = 0
    h = heuristic(initial_state)
    f = g + h

    heapq.heappush(pq, (f, g, initial_state, []))

    visited = set()

    while pq:

        f, g, current_state, path = heapq.heappop(pq)

        if current_state == goal_state:

            print("\nGoal State Reached!\n")

            step = 0

            for p in path + [current_state]:

                print(f"Step {step}:")
                print_board(p)

                g_val = step
                h_val = heuristic(p)
                f_val = g_val + h_val

                print(f"g(n) = {g_val}")
                print(f"h(n) = {h_val}")
                print(f"f(n) = {f_val}")

                print()

                step += 1

            return

        visited.add(state_to_tuple(current_state))

        for move in generate_moves(current_state):

            if state_to_tuple(move) not in visited:

                new_g = g + 1
                new_h = heuristic(move)
                new_f = new_g + new_h

                heapq.heappush(
                    pq,
                    (new_f, new_g, move, path + [current_state])
                )

# ---------------- MAIN PROGRAM ----------------

print("Enter Initial State")
print("Use 0 for blank space\n")

initial_state = []

for i in range(3):

    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    initial_state.append(row)

print("\nInitial State:\n")
print_board(initial_state)

print("\nGoal State:\n")
print_board(goal_state)

print("\nSolving using A* Algorithm...\n")

a_star(initial_state)