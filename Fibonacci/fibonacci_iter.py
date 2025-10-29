def fibonacci_iter(n):
    if n < 0:
        return -1, 1
    if n == 0:
        return 0, 1
    if n == 1:
        return 1, 1

    steps = 2  # for n=0 and n=1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
        steps += 1
    return b, steps


if __name__ == '__main__':
    n = int(input("Enter a number: "))
    fib_value, step_count = fibonacci_iter(n)
    print(f"Fibonacci({n}) = {fib_value}")
    print(f"Steps: {step_count}")
    print("Time Complexity: O(n)")
    print("Space Complexity: O(1)")
