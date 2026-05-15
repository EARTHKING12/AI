#include<iostream>

using namespace std;

int main() {

    int n;

    cout << "Enter number of elements: ";
    cin >> n;

    int arr[n];

    cout << "Enter elements:\n";

    for(int i=0; i<n; i++) {

        cin >> arr[i];
    }

    cout << "\nBefore Sorting:\n";

    for(int i=0; i<n; i++) {

        cout << arr[i] << " ";
    }

    // Selection Sort
    for(int i=0; i<n-1; i++) {

        int minidx = i;

        for(int j=i+1; j<n; j++) {

            if(arr[minidx] > arr[j]) {

                minidx = j;
            }
        }

        int temp = arr[minidx];
        arr[minidx] = arr[i];
        arr[i] = temp;
    }

    cout << "\nAfter Sorting:\n";

    for(int i=0; i<n; i++) {

        cout << arr[i] << " ";
    }

    return 0;
}