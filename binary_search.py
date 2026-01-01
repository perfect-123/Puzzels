def binary_search(arr, x):
    left = 0
    right = len(arr) - 1 

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] < x:
            left = mid + 1
        elif arr[mid] > x:
            right = mid - 1
        else:
            return mid
    return -1



def test_binary_search():
    arr = [2, 3, 4, 20, 23, 32, 41, 45]
    
    tests = [
        (2, 0, "First element"),
        (45, 7, "Last element"),
        (20, 3, "Middle element"),
        (1, -1, "Not found - smaller"),
        (100, -1, "Not found - larger"),
        (25, -1, "Not found - middle"),
    ]
    
    for target, expected, desc in tests:
        result = binary_search(arr, target)
        status = "✓" if result == expected else "✗"
        print(f"{status} {desc}")

def test_first_occurrence():
    arr = [1, 2, 4, 4, 4, 4, 7, 9]
    
    tests = [
        (4, 2, "First of many 4s"),
        (1, 0, "First element"),
        (9, 7, "Last element"),
        (7, 6, "Single occurrence"),
        (5, -1, "Not found"),
    ]
    
    for target, expected, desc in tests:
        result = binary_search_first(arr, target)
        status = "✓" if result == expected else "✗"
        print(f"{status} {desc}")



def binary_search_first(arr, x):
    left = 0
    right = len(arr) -1
    result = -1
    while left <= right:
        mid = left + (right-left) // 2
        if arr[mid] < x:
            left = mid + 1
        elif arr[mid] > x:
            right = mid - 1
        else:
            result = mid
            right = mid - 1
    return result


def test_last_occurrence():
    arr = [1, 2, 4, 4, 4, 4, 7, 9]
    
    tests = [
        (4, 5, "Last of many 4s"),
        (1, 0, "First element"),
        (9, 7, "Last element"),
        (7, 6, "Single occurrence"),
        (5, -1, "Not found"),
    ]
    
    for target, expected, desc in tests:
        result = binary_search_last(arr, target)
        status = "✓" if result == expected else "✗"
        print(f"{status} {desc}")


def binary_search_last(arr, x):
    left = 0
    right = len(arr) -1
    result = -1
    while left <= right:
        mid = left + (right - left)// 2
        if arr[mid] < x:
            left = mid + 1
        elif arr[mid] > x:
            right = mid - 1
        else: 
            result = mid
            left = mid + 1
    return result

def test_insertion_point():
    arr = [2, 4, 6, 8, 10]
    
    tests = [
        (6, 2, "Found - return index"),
        (1, 0, "Insert at beginning"),
        (11, 5, "Insert at end"),
        (5, 2, "Insert in middle"),
        (7, 3, "Insert in middle"),
    ]
    
    for target, expected, desc in tests:
        result = binary_search_insert(arr, target)
        status = "✓" if result == expected else "✗"
        print(f"{result}-> check:{status} {desc}")


def binary_search_insert(arr, x):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] < x:
            left = mid + 1
        elif arr[mid] > x:
            right = mid - 1
        else:
            return mid
    return left



if __name__ == '__main__':
    test_insertion_point()