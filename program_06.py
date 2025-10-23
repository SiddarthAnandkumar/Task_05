n = int(input("Enter number of terms: "))

fibonacci = lambda n: [0, 1] if n <= 2 else [0, 1] + [0]*(n-2)

series = fibonacci(n)

for i in range(2, n):
    series[i] = series[i-1] + series[i-2]

print("Fibonacci series:", series)
