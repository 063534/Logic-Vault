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
            return mid # Target found!
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1 # Target not found

if __name__ == "__main__":
    # Sorted list is a MUST for Binary Search
    data = [10, 22, 35, 47, 50, 63, 75, 88, 99]
    target = 63
    
    index = binary_search(data, target)
    
    if index != -1:
        print(f"Success: Element found at index {index}")
    else:
        print("Error: Element not found in the vault.")