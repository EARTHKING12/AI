# Prim's Algorithm

INF = 9999999

n = int(input("Enter number of vertices: "))

graph = []

print("Enter adjacency matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

selected = [False] * n

selected[0] = True

print("\nEdge : Weight\n")

edge_count = 0
total_cost = 0

while edge_count < n - 1:

    minimum = INF
    x = 0
    y = 0

    for i in range(n):

        if selected[i]:

            for j in range(n):

                if (not selected[j]) and graph[i][j]:

                    if minimum > graph[i][j]:
                        minimum = graph[i][j]
                        x = i
                        y = j

    print(f"{x} - {y} : {graph[x][y]}")

    total_cost += graph[x][y]

    selected[y] = True
    edge_count += 1

print("\nMinimum Cost =", total_cost)


#output:
'''
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> python .\prims.py
Enter number of vertices: 4
Enter adjacency matrix:
0 10 6 5
10 0 0 15
6 0 0 4
5 15 4 0

Edge : Weight

0 - 3 : 5
3 - 2 : 4
0 - 1 : 10

Minimum Cost = 19
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> '''