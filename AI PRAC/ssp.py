# Dijkstra's Algorithm

import sys

# Input number of vertices
n = int(input("Enter number of vertices: "))

graph = []

print("Enter adjacency matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

source = int(input("Enter source vertex: "))

distance = [sys.maxsize] * n
visited = [False] * n

distance[source] = 0

for count in range(n):

    min_distance = sys.maxsize
    u = -1

    # Find minimum distance vertex
    for i in range(n):

        if not visited[i] and distance[i] < min_distance:

            min_distance = distance[i]
            u = i

    visited[u] = True

    # Update distances
    for v in range(n):

        if graph[u][v] > 0 and not visited[v]:

            if distance[v] > distance[u] + graph[u][v]:

                distance[v] = distance[u] + graph[u][v]

print("\nShortest Distance from Source:\n")

for i in range(n):

    print(f"{source} --> {i} = {distance[i]}")