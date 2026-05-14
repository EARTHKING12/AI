#include<iostream>

using namespace std;

#define N 4

int board[N][N];

bool col[N];
bool diag1[2*N-1];
bool diag2[2*N-1];

void printBoard() {

    for(int i=0; i<N; i++) {

        for(int j=0; j<N; j++) {

            cout << board[i][j] << " ";
        }

        cout << endl;
    }
}

bool solve(int row) {

    if(row == N) {

        printBoard();
        return true;
    }

    for(int c=0; c<N; c++) {

        if(!col[c] && !diag1[row+c] && !diag2[row-c+N-1]) {

            board[row][c] = 1;

            col[c] = true;
            diag1[row+c] = true;
            diag2[row-c+N-1] = true;

            if(solve(row+1)) {

                return true;
            }

            // Backtracking
            board[row][c] = 0;

            col[c] = false;
            diag1[row+c] = false;
            diag2[row-c+N-1] = false;
        }
    }

    return false;
}

int main() {

    solve(0);

    return 0;
}