# Selection Sort using Greedy Approach

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    val = int(input(f"Enter element {i+1}: "))
    arr.append(val)

print("\nOriginal Array:")
print(arr)

# Selection Sort
for i in range(n):

    min_index = i

    for j in range(i + 1, n):

        if arr[j] < arr[min_index]:
            min_index = j

    # Swap
    arr[i], arr[min_index] = arr[min_index], arr[i]

    print(f"\nStep {i+1}:")
    print(arr)

print("\nSorted Array:")
print(arr)


#OUTPUT:-
'''
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> python .\greedy.py
Enter number of elements: 5
Enter element 1: 23
Enter element 2: 43
Enter element 3: 55 
Enter element 4: 12
Enter element 5: 65

Original Array:
[23, 43, 55, 12, 65]

Step 1:
[12, 43, 55, 23, 65]

Step 2:
[12, 23, 55, 43, 65]

Step 3:
[12, 23, 43, 55, 65]

Step 4:
[12, 23, 43, 55, 65]

Step 5:
[12, 23, 43, 55, 65]

Sorted Array:
[12, 23, 43, 55, 65]
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> 
'''