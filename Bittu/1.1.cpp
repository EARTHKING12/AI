// 1.     Implement depth first search algorithm and Breadth First Search algorithm, Use an undirected   
//         graph and develop a recursive algorithm for searching all the vertices of a graph or tree data 
//         structure.


#include<iostream>
#include<vector>
#include<queue>

using namespace std;


void DFS(int node, vector<int> graph[], vector<bool> &visited){
    visited[node] = true;
    
    cout<< node<<" ";
    
    for(int neighbor : graph[node]){
        if(!visited[neighbor]){
            DFS(neighbor, graph, visited);
        }
    }
}


void BFS(int start, vector<int> graph[], int vertices){
    vector<bool> visited(vertices, false);
    queue<int> q;
    
    q.push(start);
    visited[start] = true;
    
    while(!q.empty()){
        int node =q.front();
        q.pop();
        cout<<node<<" ";
        
        for(int neighbor: graph[node]){
            if(!visited[neighbor]){
                visited[neighbor] =true;
                q.push(neighbor);
            }
        }
    }
}



int main(){
    int vertices, edges;
    
    cout<<"ENter number of vertices: ";
    cin>> vertices;
    
    cout<<"Enter number of edges";
    cin>> edges;
    
    vector<int> graph[vertices];
    cout<<"\nEnter Edges (u v):\n";
    
    
    for(int i=0;i<edges; i++){
        int u, v;
        cin>>u>>v;
        
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    
    int start;
    cout<<"Enter starting vertex: ";
    cin>>start;
    
    cout<<"\nBFS";
    BFS(start, graph, vertices);
    
    vector<bool> visited(vertices, false);
    
    cout<<"\nDFS\n";
    DFS(start, graph, visited);
}


// Enter number of vertices: 5
// Enter number of edges: 6

// Enter Edges (u v):
// 0 1
// 0 2
// 1 3
// 1 4
// 2 4
// 3 4

// Enter starting vertex: 0


