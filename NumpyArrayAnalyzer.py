
import numpy as np

n = int(input("Enter number of elements: "))
numbers = list(map(int, input("Enter the numbers: ").split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")
print("Sliced Array:", arr[1::2])

result = arr + 5
print("After Adding 5:", result)
