def fibonacci(n):
   
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)


# Example usage: Print first 10 Fibonacci numbers
n_terms = 10
print("Fibonacci Series:")
for i in range(n_terms):
    print(fibonacci(i), end=" ")

