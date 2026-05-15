#include<iostream>
#include<vector>
#include<queue>
#include<algorithm>

using namespace std;

struct Node {

    int vertex;
    int g;
    int h;
    int f;

    bool operator<(const Node& other) const {

        return f > other.f;
    }
};

int main() {

    int n, e;

    cout << "Enter number of nodes: ";
    cin >> n;

    vector<vector<pair<int,int>>> adj(n);

    cout << "Enter number of edges: ";
    cin >> e;

    cout << "Enter edges (u v weight):\n";

    for(int i=0; i<e; i++) {

        int u,v,w;
        cin >> u >> v >> w;

        adj[u].push_back({v,w});
        adj[v].push_back({u,w});
    }

    vector<int> h(n);

    cout << "Enter heuristic values:\n";

    for(int i=0; i<n; i++) {

        cin >> h[i];
    }

    int start, goal;

    cout << "Enter start node: ";
    cin >> start;

    cout << "Enter goal node: ";
    cin >> goal;

    priority_queue<Node> pq;

    vector<int> visited(n,0);
    vector<int> parent(n,-1);

    pq.push({start,0,h[start],h[start]});

    while(!pq.empty()) {

        Node cur = pq.top();
        pq.pop();

        int u = cur.vertex;

        if(visited[u])
            continue;

        visited[u] = 1;

        cout << "\nCurrent Node = " << u << endl;
        cout << "g = " << cur.g << endl;
        cout << "h = " << cur.h << endl;
        cout << "f = " << cur.f << endl;

        if(u == goal) {

            cout << "\nGoal Reached\n";

            vector<int> path;

            int temp = goal;

            while(temp != -1) {

                path.push_back(temp);
                temp = parent[temp];
            }

            reverse(path.begin(), path.end());

            cout << "Path: ";

            for(int i=0; i<path.size(); i++) {

                cout << path[i];

                if(i != path.size()-1)
                    cout << " -> ";
            }

            cout << "\nTotal Cost = " << cur.g << endl;

            break;
        }

        for(auto x : adj[u]) {

            int v = x.first;
            int w = x.second;

            if(!visited[v]) {

                int newg = cur.g + w;
                int newf = newg + h[v];

                pq.push({v,newg,h[v],newf});

                parent[v] = u;
            }
        }
    }

    return 0;
}