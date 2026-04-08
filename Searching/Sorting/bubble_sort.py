def bubble_sort(arr):
    """
    Standard Bubble Sort Algorithm
    Complexity: O(n^2)
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

if __name__ == "__main__":
    unsorted_data = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original: {unsorted_data}")
    sorted_result = bubble_sort(unsorted_data)
    print(f"Sorted:   {sorted_result}")