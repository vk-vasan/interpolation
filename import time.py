import time
import sys
import matplotlib.pyplot as plt

# Function to perform Interpolation Search
def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and key >= arr[low] and key <= arr[high]:
        comparisons += 1

        # If only one element remains
        if low == high:
            if arr[low] == key:
                return low, comparisons
            return -1, comparisons

        # Interpolation formula
        pos = low + ((high - low) * (key - arr[low])) // (arr[high] - arr[low])

        comparisons += 1

        if arr[pos] == key:
            return pos, comparisons
        elif arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons


n = int(input("Enter number of elements: "))

# Generate uniformly distributed sorted array
arr = list(range(1, n + 1))

print("\nGenerated Array:")
print(arr[:50], "..." if n > 50 else "")  # Show first 50 elements only

key = int(input("\nEnter search key: "))

# Measure execution time
start_time = time.perf_counter()

position, comparisons = interpolation_search(arr, key)

end_time = time.perf_counter()

execution_time = (end_time - start_time) * 1e6  # microseconds

# Display result
if position != -1:
    print(f"\nElement found at position: {position}")
else:
    print("\nElement not found.")

print(f"Number of Comparisons: {comparisons}")
print(f"Execution Time: {execution_time:.4f} microseconds")

# Space Complexity
space_complexity = sys.getsizeof(arr)
print(f"Approximate Space Used: {space_complexity} bytes")

print("\nComplexity Analysis:")
print("Best Case Time Complexity: O(1)")
print("Average Case Time Complexity: O(log log n)")
print("Worst Case Time Complexity: O(n)")
print("Space Complexity: O(1) (excluding input array)")


sizes = [100, 500, 1000, 5000, 10000, 50000, 100000]
times = []

for size in sizes:
    test_arr = list(range(1, size + 1))
    search_key = size // 2

    start = time.perf_counter()
    interpolation_search(test_arr, search_key)
    end = time.perf_counter()

    times.append((end - start) * 1e6)


plt.figure(figsize=(8, 5))
plt.plot(sizes, times, marker='o')
plt.title("Interpolation Search Performance")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (microseconds)")
plt.grid(True)
plt.show()