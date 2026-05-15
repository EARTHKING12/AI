
// 4.   Implement a solution for a Constraint Satisfaction Problem using Branch and Bound and   
//        Backtracking for n-queens problem or a graph colouring problem

#include<iostream>
#include<cmath>
using namespace std;

int x[20], count = 1;
//count keeps track of solution count..how many solution we get
// x[i] stores the position of queen in row i 
// x[2]=4 means queen in row 2 is placed in column 4
bool place(int r, int c) {   //func checks whether we can place the queen here or not  r=row and c= column
    for (int i = 1; i < r; i++)
        if (x[i] == c || abs(x[i] - c) == abs(i - r))
            return false;
    return true;
}

void NQueen(int r, int n) {
    if (r > n) {
        cout << "\n\nSOLUTION: " << count++ << "\n\n";
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++)
                if(x[i]==j){
                    cout<<" Q ";
                }
                else{
                    cout<<" - ";
                }
            cout << endl;
        }
    } else {
        for (int c = 1; c <= n; c++) {
            if (place(r, c)) {

                x[r] = c;
                NQueen(r + 1, n);
            }
        }
    }
}

int main() {
    int n;
    cout << "ENTER THE NUMBER OF QUEEN'S: ";
    cin >> n;
    NQueen(1, n);
    return 0;
}




/*
or

#include<iostream>
#include<vector>
using namespace std;

class Solution{
public:
    bool isSafe(vector<string> &board, int row, int col, int n){
        //check column
        for(int i=0;i<n;i++){
            if(board[i][col]=='Q'){
                return false;
            }
        }


//check left diagonal
        for(int i=row-1, j= col-1; i>=0 && j>=0; i-- , j-- ){
            if(board[i][j] == 'Q'){
                return false;
            }
        }

        for(int i=row-1, j=col+1; i>=0 && j<n; i-- && j++){
            if(board[i][j] == 'Q'){
                return false;
            }
        }
        return true;        
    }
    

    void NQueens(vector<string> &board, int row, int n, vector<vector<string>> &ans){
        if(row == n){
            ans.push_back(board);
            return;
        }

        for(int col=0;col<n;col++){
            if(isSafe(board,row,col,n)){
                board[row][col] = 'Q';
                NQueens(board, row+1,n, ans);
                board[row][col] = '.';
            }
        }
    }

    // void branchBound(vector<string> board, int row, int n, vector<vector<string>> &ans, vector<int> &cols, vector<int> &leftDiag, vector<int> &rightDiag){
    //     if(row == n){
    //         ans.push_back(board);
    //         return;
    //     }

    //     for(int col=0;col< n;col++){
    //         if(cols[col] == 0 && leftDiag[row-col+n-1]== 0 && rightDiag[row + col]==0){
    //             board[row][col] = 'Q';

    //             cols[col] =1;
    //             leftDiag[row-col+n-1] = 1;
    //             rightDiag[row+col] = 1;

    //             branchBound(board, row+1, n, ans, cols, leftDiag, rightDiag);
    //             board[row][col] = '.';

    //             cols[col]=0;
    //             leftDiag[row-col+n-1] =0;
    //             rightDiag[row+col]=0;
    //         }
    //     }
    // }


};

int main(){
    int n;
    cout<<"Enter number of queens";
    cin>>n;

    Solution obj;

    vector<string> board1(n, string(n, '.'));
    vector<vector<string>> ans1;

    obj.NQueens(board1, 0, n, ans1);
    cout<<ans1.size();

    for(int k=0;k<ans1.size();k++){
        cout<<"\nSolution"<<k+1<<":\n";

        for(string row : ans1[k]){
            cout<<row<<endl;
        }
    }

    // vector<string> board2(n, string(n, '.'));
    // vector<vector<string>> ans2;

    // vector<int> cols(n,0);
    // vector<int> leftDiag(2*n, 0);
    // vector<int> rightDiag(2*n, 0);
    // obj.branchBound(board2, 0,n,ans2,cols,leftDiag,rightDiag);

    // cout<<"Branch and Bound solutions"<<ans2.size()<<endl;

    // for(int k=0;k<ans2.size();k++){
    //     cout<<"Solutions\n: "<<k+1<<"\n:";

    //     for(string row: ans2[k]){
    //         cout<< row<<endl;
    //     }
    // }
}


*/