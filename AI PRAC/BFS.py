# Breadth First Search using Undirected Graph

from collections import deque

# Function for BFS traversal
def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


# Input number of vertices and edges
vertices = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))

# Creating adjacency list
graph = {}

# Input vertices
for i in range(vertices):
    vertex = input(f"Enter vertex {i+1}: ")
    graph[vertex] = []

# Input edges
print("\nEnter edges (vertex1 vertex2):")

for i in range(edges):
    u, v = input().split()

    # Undirected graph
    graph[u].append(v)
    graph[v].append(u)

# Starting vertex
start_vertex = input("\nEnter starting vertex for BFS: ")

# BFS Traversal
print("\nBFS Traversal:")
bfs(graph, start_vertex)