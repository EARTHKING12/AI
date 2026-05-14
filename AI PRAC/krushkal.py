# Kruskal Algorithm

class Graph:

    def __init__(self, vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    def find(self, parent, i):

        if parent[i] == i:
            return i

        return self.find(parent, parent[i])

    def union(self, parent, rank, x, y):

        xroot = self.find(parent, x)
        yroot = self.find(parent, y)

        if rank[xroot] < rank[yroot]:
            parent[xroot] = yroot

        elif rank[xroot] > rank[yroot]:
            parent[yroot] = xroot

        else:
            parent[yroot] = xroot
            rank[xroot] += 1

    def kruskal(self):

        result = []

        i = 0
        e = 0

        self.graph = sorted(self.graph, key=lambda item: item[2])

        parent = []
        rank = []

        for node in range(self.V):
            parent.append(node)
            rank.append(0)

        while e < self.V - 1:

            u, v, w = self.graph[i]
            i += 1

            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:

                e += 1
                result.append([u, v, w])

                self.union(parent, rank, x, y)

        print("\nEdges in MST")

        total = 0

        for u, v, weight in result:
            print(f"{u} -- {v} == {weight}")
            total += weight

        print("Minimum Cost =", total)

# Main Program

v = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

g = Graph(v)

print("Enter edges: u v weight")

for i in range(e):
    u, vtx, w = map(int, input().split())
    g.add_edge(u, vtx, w)

g.kruskal()