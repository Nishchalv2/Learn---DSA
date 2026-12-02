def largestElement(arr):
    largest = arr[0]
    for i in arr:
        largest = max(largest, i)
    return largest

arr = [12,45,21,33,4,4,6,34,12,32,56]

print(largestElement(arr))