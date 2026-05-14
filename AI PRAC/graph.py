import tkinter as tk
import time

# ---------------- GRAPH DATA ----------------

graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

n = len(graph)

# Number of colors
m = 3

# Available colors
colors_list = ["red", "green", "blue", "yellow"]

# Store assigned colors
color = [-1] * n

# Node positions
positions = [
    (100, 100),
    (300, 100),
    (100, 300),
    (300, 300)
]

# ---------------- GUI WINDOW ----------------

root = tk.Tk()

root.title("CSP Graph Coloring")

root.geometry("500x550")

canvas = tk.Canvas(root,
                   width=400,
                   height=400,
                   bg="white")

canvas.pack(pady=10)

nodes = []

# ---------------- DRAW EDGES ----------------

for i in range(n):

    for j in range(i + 1, n):

        if graph[i][j] == 1:

            x1, y1 = positions[i]
            x2, y2 = positions[j]

            canvas.create_line(
                x1,
                y1,
                x2,
                y2,
                width=2
            )

# ---------------- DRAW NODES ----------------

for i, (x, y) in enumerate(positions):

    node = canvas.create_oval(
        x - 25,
        y - 25,
        x + 25,
        y + 25,
        fill="gray"
    )

    canvas.create_text(
        x,
        y,
        text=str(i),
        fill="white",
        font=("Arial", 14, "bold")
    )

    nodes.append(node)

# ---------------- CHECK SAFE ----------------

def is_safe(v, c):

    for i in range(n):

        if graph[v][i] == 1 and color[i] == c:

            return False

    return True

# ---------------- UPDATE GUI ----------------

def update_gui(message):

    # Update label
    status_label.config(text=message)

    # Update node colors
    for i in range(n):

        if color[i] != -1:

            canvas.itemconfig(
                nodes[i],
                fill=colors_list[color[i]]
            )

        else:

            canvas.itemconfig(
                nodes[i],
                fill="gray"
            )

    root.update()

    time.sleep(1)

# ---------------- PRINT TERMINAL SOLUTION ----------------

def print_solution():

    print("\nFINAL COLOR ASSIGNMENT\n")

    for i in range(n):

        print(f"Vertex {i} --> {colors_list[color[i]]}")

# ---------------- BACKTRACKING ----------------

def solve_backtracking(v=0):

    # Base Condition
    if v == n:

        update_gui("✔ Solution Found Using Backtracking")

        print("\n✔ SOLUTION FOUND USING BACKTRACKING")

        print_solution()

        return True

    # Try colors
    for c in range(m):

        print(f"\nTrying Vertex {v} = {colors_list[c]}")

        update_gui(
            f"Trying Vertex {v} = {colors_list[c]}"
        )

        if is_safe(v, c):

            color[v] = c

            print(f"✔ Assigned Vertex {v} = {colors_list[c]}")

            update_gui(
                f"✔ Assigned Vertex {v} = {colors_list[c]}"
            )

            # Recursive call
            if solve_backtracking(v + 1):

                return True

            # Backtracking
            print(f"↩ Backtracking Vertex {v}")

            color[v] = -1

            update_gui(
                f"↩ Backtracking Vertex {v}"
            )

        else:

            print(f"✖ Conflict at Vertex {v} = {colors_list[c]}")

            update_gui(
                f"✖ Conflict at Vertex {v} = {colors_list[c]}"
            )

    return False

# ---------------- BRANCH & BOUND ----------------

def solve_branch_bound(v=0):

    # Base condition
    if v == n:

        update_gui("✔ Solution Found Using Branch & Bound")

        print("\n✔ SOLUTION FOUND USING BRANCH & BOUND")

        print_solution()

        return True

    for c in range(m):

        if is_safe(v, c):

            color[v] = c

            print(f"\n[B&B] Assign Vertex {v} = {colors_list[c]}")

            update_gui(
                f"[B&B] Assign Vertex {v} = {colors_list[c]}"
            )

            if solve_branch_bound(v + 1):

                return True

            # Backtrack
            print(f"[B&B] Backtracking Vertex {v}")

            color[v] = -1

            update_gui(
                f"[B&B] Backtracking Vertex {v}"
            )

        else:

            print(f"[B&B] Pruned Vertex {v} = {colors_list[c]}")

            update_gui(
                f"[B&B] Pruned Vertex {v} = {colors_list[c]}"
            )

    return False

# ---------------- BUTTON FUNCTIONS ----------------

def run_backtracking():

    global color

    color = [-1] * n

    print("\nRUNNING BACKTRACKING...\n")

    solve_backtracking()

def run_branch_bound():

    global color

    color = [-1] * n

    print("\nRUNNING BRANCH & BOUND...\n")

    solve_branch_bound()

# ---------------- BUTTONS ----------------

frame = tk.Frame(root)

frame.pack(pady=10)

btn1 = tk.Button(
    frame,
    text="Run Backtracking",
    command=run_backtracking,
    bg="lightblue",
    font=("Arial", 11, "bold"),
    width=18
)

btn1.grid(row=0, column=0, padx=10)

btn2 = tk.Button(
    frame,
    text="Run Branch & Bound",
    command=run_branch_bound,
    bg="lightgreen",
    font=("Arial", 11, "bold"),
    width=18
)

btn2.grid(row=0, column=1, padx=10)

# ---------------- STATUS LABEL ----------------

status_label = tk.Label(
    root,
    text="Click Button To Start",
    font=("Arial", 12, "bold")
)

status_label.pack(pady=10)

# ---------------- GRAPH INFO ----------------

info = tk.Label(
    root,
    text="Graph Coloring Using CSP\nBacktracking + Branch & Bound",
    font=("Arial", 12)
)

info.pack()

# ---------------- MAIN LOOP ----------------

root.mainloop()