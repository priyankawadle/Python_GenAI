def fibonacci_series(limit):
    """Return the Fibonacci series up to the given limit (exclusive)."""
    series = []
    a, b = 0, 1
    while a < limit:
        series.append(a)
        a, b = b, a + b
    return series

if __name__ == "__main__":
    limit = int(input("Enter the limit for Fibonacci series: "))
    print("Fibonacci series up to", limit, ":", fibonacci_series(limit))