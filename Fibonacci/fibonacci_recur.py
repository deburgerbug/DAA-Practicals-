def fibonacci_recur(n):

    if n < 0:
        return -1, 1
    if n == 0 or n == 1:
        return n, 1

    fib1, steps1 = fibonacci_recur(n - 1)
    fib2, steps2 = fibonacci_recur(n - 2)
    return fib1 + fib2, steps1 + steps2 + 1


if __name__ == '__main__':
    n = int(input("Enter a number: "))
    fib_value, step_count = fibonacci_recur(n)
    print(f"Fibonacci({n}) = {fib_value}")
    print(f"Steps: {step_count}")
    print("Time Complexity: O(2^n)")
    print("Space Complexity: O(n)")
