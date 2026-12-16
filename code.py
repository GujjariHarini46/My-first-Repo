a = [10, 20, 30, 40, 50]

key = 30

low = 0
high = len(a) - 1

while low <= high:
    mid = (low + high) // 

    if a[mid] == key:
        print("Element found")
        break

    elif key > a[mid]:
        low = mid + 1

    else:
        high = mid - 1

else:
    print("Element not found")