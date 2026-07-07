"""Fibonacci Sort Algorithm Implementation

A sorting algorithm based on Fibonacci numbers. This implementation uses
a gap sequence derived from Fibonacci numbers, similar to Shell sort
but with gaps generated from the Fibonacci sequence.
"""


def generate_fibonacci_gaps(n: int) -> list[int]:
    """Generate Fibonacci-based gap sequence for sorting.
    
    Args:
        n: Size of the array to sort
        
    Returns:
        List of gap values in descending order
    """
    if n <= 1:
        return [1]
    
    gaps = []
    fib1, fib2 = 1, 1
    
    while fib2 < n:
        gaps.append(fib2)
        fib1, fib2 = fib2, fib1 + fib2
    
    gaps.reverse()
    return gaps if gaps else [1]


def fibonacci_sort(arr: list) -> list:
    """Sort an array using Fibonacci gap sequence (similar to Shell sort).
    
    Args:
        arr: List of comparable elements to sort
        
    Returns:
        Sorted list (modifies a copy, not the original)
    """
    if not arr or len(arr) <= 1:
        return list(arr)
    
    result = list(arr)
    gaps = generate_fibonacci_gaps(len(result))
    
    for gap in gaps:
        for i in range(gap, len(result)):
            temp = result[i]
            j = i
            
            while j >= gap and result[j - gap] > temp:
                result[j] = result[j - gap]
                j -= gap
            
            result[j] = temp
    
    return result


def fibonacci_sort_inplace(arr: list) -> None:
    """Sort an array in place using Fibonacci gap sequence.
    
    Args:
        arr: List of comparable elements to sort (modified in place)
    """
    if not arr or len(arr) <= 1:
        return
    
    gaps = generate_fibonacci_gaps(len(arr))
    
    for gap in gaps:
        for i in range(gap, len(arr)):
            temp = arr[i]
            j = i
            
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            
            arr[j] = temp


if __name__ == "__main__":
    # Example usage
    data = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30, 28, 45, 68, 93, 17]
    
    print(f"Original array: {data}")
    print(f"Sorted array:   {fibonacci_sort(data)}")
    
    # Test in-place version
    test_data = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30, 28, 45, 68, 93, 17]
    fibonacci_sort_inplace(test_data)
    print(f"In-place sorted: {test_data}")
    
    # Edge cases
    print(f"Empty list:      {fibonacci_sort([])}")
    print(f"Single element:  {fibonacci_sort([42])}")
    print(f"Already sorted:  {fibonacci_sort([1, 2, 3, 4, 5])}")
    print(f"Reverse sorted:  {fibonacci_sort([5, 4, 3, 2, 1])}")
