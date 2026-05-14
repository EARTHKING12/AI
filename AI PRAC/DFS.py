# Depth First Search using an Undirected Graph

# Function for DFS traversal
def dfs(graph, start, visited):
    visited.add(start)
    print(start, end=" ")

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


# Taking number of vertices and edges
vertices = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))

# Creating graph using adjacency list
graph = {}

# Initialize empty list for each vertex
for i in range(vertices):
    vertex = input(f"Enter vertex {i+1}: ")
    graph[vertex] = []

# Taking edges as input
print("\nEnter edges (vertex1 vertex2):")

for i in range(edges):
    u, v = input().split()

    # Undirected graph
    graph[u].append(v)
    graph[v].append(u)

# Starting vertex
start_vertex = input("\nEnter starting vertex for DFS: ")

# DFS Traversal
print("\nDFS Traversal:")
visited = set()
dfs(graph, start_vertex, visited)