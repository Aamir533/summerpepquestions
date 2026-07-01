def performOperations(arr, operations):
    for left, right in operations:
        arr[left:right + 1] = arr[left:right + 1][::-1]
    return arr


# Input
n = int(input())

arr = []
for _ in range(n):
    arr.append(int(input()))

q = int(input())

# Number of columns (always 2)
m = int(input())

operations = []
for _ in range(q):
    l, r = map(int, input().split())
    operations.append((l, r))

# Output
result = performOperations(arr, operations)
print(*result)