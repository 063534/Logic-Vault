import time

def binary_search(arr, target):
    """
    Standard Binary Search Implementation
    Complexity: O(log n)
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def run_test(data, target, test_name):
    print(f"--- Running Test: {test_name} ---")
    start_time = time.perf_counter() # High precision timer
    result = binary_search(data, target)
    end_time = time.perf_counter()
    
    execution_time = (end_time - start_time) * 1000 # Convert to milliseconds
    
    if result != -1:
        print(f"Result: Success! Element found at index {result}")
    else:
        print("Result: Element not found.")
    
    print(f"Performance: {execution_time:.6f} ms")
    print("-" * 30)

if __name__ == "__main__":
    # Case 1: Standard Search
    sample_data = [10, 22, 35, 47, 50, 63, 75, 88, 99]
    run_test(sample_data, 63, "Standard Search")
    
    # Case 2: Target not in list (Edge Case)
    run_test(sample_data, 100, "Missing Element")
    
    # Case 3: Empty list (Edge Case)
    run_test([], 50, "Empty List")