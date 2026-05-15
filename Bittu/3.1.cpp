      
// 3.      Implement Greedy search algorithm for any of the following application: 
//                 I. Selection Sort 
//                 II. Prim's Minimal Spanning Tree Algorithm 
//                 III. Kruskal's Minimal Spanning Tree Algorithm 
//                 IV. Dijkstra's Minimal Spanning Tree Algorithm 


#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Edge {
    int src, dest, weight;
};

bool compareEdges(const Edge& e1, const Edge& e2) {
    return e1.weight < e2.weight;
}

int findParent(vector<int>& parent, int u) {
    if (parent[u] != u)
        parent[u] = findParent(parent, parent[u]);
    return parent[u];
}

void unionSets(vector<int>& parent, vector<int>& rank, int x, int y) {
    int xroot = findParent(parent, x);
    int yroot = findParent(parent, y);

    if (rank[xroot] < rank[yroot]) {
        parent[xroot] = yroot;
    } else if (rank[xroot] > rank[yroot]) {
        parent[yroot] = xroot;
    } else {
        parent[yroot] = xroot;
        rank[xroot]++;
    }
}

vector<Edge> KruskalsMST(vector<Edge>& edges, int V) {
    vector<Edge> result;
    vector<int> parent(V);
    vector<int> rank(V, 0);

    sort(edges.begin(), edges.end(), compareEdges);

    for (int i = 0; i < V; i++) {
        parent[i] = i;
    }

    int i = 0;

    while (i < edges.size() && result.size() < V - 1) {
        Edge next_edge = edges[i++];

        int x = findParent(parent, next_edge.src);
        int y = findParent(parent, next_edge.dest);

        if (x != y) {
            result.push_back(next_edge);
            unionSets(parent, rank, x, y);
        }
    }

    return result;
}

int main() {
    vector<Edge> edges = {
        {0, 1, 4},
        {0, 2, 3},
        {1, 2, 1},
        {1, 3, 2},
        {2, 3, 4},
        {4, 5, 3},
        {5, 6, 1}
    };

    int V = 7;

    vector<Edge> mst = KruskalsMST(edges, V);

    cout << "Edges in the constructed MST:\n";
    for (Edge edge : mst) {
        cout << edge.src << " -- " << edge.dest << " == " << edge.weight << endl;
    }

    return 0;
}


/*

#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Structure for edge
struct Edge {
    int src, dest, weight;
};

// Compare edges according to weight
bool compareEdges(Edge a, Edge b) {
    return a.weight < b.weight;
}

// Find parent
int findParent(vector<int>& parent, int node) {

    if (parent[node] == node)
        return node;

    return parent[node] = findParent(parent, parent[node]);
}

// Union of sets
void unionSets(vector<int>& parent, vector<int>& rank, int x, int y) {

    int xroot = findParent(parent, x);
    int yroot = findParent(parent, y);

    if (rank[xroot] < rank[yroot]) {
        parent[xroot] = yroot;
    }
    else if (rank[xroot] > rank[yroot]) {
        parent[yroot] = xroot;
    }
    else {
        parent[yroot] = xroot;
        rank[xroot]++;
    }
}

// Kruskal Algorithm
void kruskalsMST(vector<Edge>& edges, int V) {

    vector<Edge> result;

    vector<int> parent(V);
    vector<int> rank(V, 0);

    // Initialize parent
    for (int i = 0; i < V; i++) {
        parent[i] = i;
    }

    // Sort edges
    sort(edges.begin(), edges.end(), compareEdges);

    int totalWeight = 0;

    // Process edges
    for (Edge edge : edges) {

        int x = findParent(parent, edge.src);
        int y = findParent(parent, edge.dest);

        // If no cycle
        if (x != y) {

            result.push_back(edge);
            totalWeight += edge.weight;

            unionSets(parent, rank, x, y);
        }
    }

    // Display MST
    cout << "\nEdges in Minimum Spanning Tree:\n";

    for (Edge edge : result) {
        cout << edge.src
             << " -- "
             << edge.dest
             << " == "
             << edge.weight << endl;
    }

    cout << "\nTotal Minimum Cost = "
         << totalWeight << endl;
}

int main() {

    int V, E;

    cout << "===== Kruskal's Minimum Spanning Tree =====\n";

    // Input vertices and edges
    cout << "\nEnter number of vertices: ";
    cin >> V;

    cout << "Enter number of edges: ";
    cin >> E;

    vector<Edge> edges;

    cout << "\nEnter edges in format:\n";
    cout << "Source Destination Weight\n\n";

    // Input all edges
    for (int i = 0; i < E; i++) {

        Edge edge;

        cout << "Edge " << i + 1 << ": ";

        cin >> edge.src >> edge.dest >> edge.weight;

        edges.push_back(edge);
    }

    // Run Kruskal Algorithm
    kruskalsMST(edges, V);

    return 0;
}
*/