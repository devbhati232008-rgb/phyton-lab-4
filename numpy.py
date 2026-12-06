import numpy as np

n = int(input())
lst = list(map(int, input().split()))

arr = np.array(lst)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))
print("Elements at odd indices:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)