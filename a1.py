# Fibonacci Numbers


def fib_iterative(n):
    """
    Iterative approach to generate Fibonacci numbers
    Time Complexity: O(n) - Single loop from 2 to n
    Space Complexity: O(n) - Stores all n Fibonacci numbers in list
    """
    d = [0, 1]
    for i in range(2, n):
        d.append(d[i - 1] + d[i - 2])
    print(d)


hashmap = {0: 0, 1: 1}


def fib_recursive_helper(n):
    """
    Helper function for recursive Fibonacci with memoization
    Time Complexity: O(n) - Each number calculated once and cached
    Space Complexity: O(n) - Hashmap stores n entries + O(n) recursion stack
    """
    if n in hashmap:
        return hashmap[n]
    hashmap[n] = fib_recursive_helper(n - 1) + fib_recursive_helper(n - 2)
    return hashmap[n]


def fib_recursive(n):
    """
    Recursive approach with memoization to generate Fibonacci numbers
    Time Complexity: O(n) - Calls helper function n times
    Space Complexity: O(n) - Hashmap and recursion stack
    """
    for i in range(n):
        print(fib_recursive_helper(i), end=" ")
    print()
