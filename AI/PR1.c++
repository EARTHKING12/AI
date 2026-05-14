#include<iostream>
#include<vector>
#include<queue>

using namespace std;

// DFS Function
void DFS(int node, vector<vector<int>>& adj, vector<bool>& visited) {

    visited[node] = true;
    cout << node << " ";

    for(int neighbor : adj[node]) {

        if(!visited[neighbor]) {

            DFS(neighbor, adj, visited);
        }
    }
}

// BFS Function
void BFS(int start, vector<vector<int>>& adj) {

    vector<bool> visited(adj.size(), false);

    queue<int> q;

    visited[start] = true;
    q.push(start);

    while(!q.empty()) {

        int node = q.front();
        q.pop();

        cout << node << " ";

        for(int neighbor : adj[node]) {

            if(!visited[neighbor]) {

                visited[neighbor] = true;
                q.push(neighbor);
            }
        }
    }
}

int main() {

    int n = 10;

    vector<vector<int>> adj(n);
    vector<bool> visited(n, false);

    // Undirected Graph
    adj[0] = {1,2,3};
    adj[1] = {0,4,5};
    adj[2] = {0,6};
    adj[3] = {0,7,8};
    adj[4] = {1};
    adj[5] = {1,9};
    adj[6] = {2};
    adj[7] = {3};
    adj[8] = {3};
    adj[9] = {5};

    cout << "DFS Traversal: ";
    DFS(0, adj, visited);

    cout << endl;

    cout << "BFS Traversal: ";
    BFS(0, adj);

    return 0;
}