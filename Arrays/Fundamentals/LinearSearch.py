def linearSearch(arr,target):
    for i in arr:
        if i == target:
            print("Element found")
            break
    else:
        print("Element not Found")

arr = [1,4,2,7,5,4,3,9,12,43]
target = 12

linearSearch(arr,target)
