# Recursive approach
def power_recursive(a, n):
    if n == 0:
        return 1
    return a * power_recursive(a, n - 1)

# Iterative approach
def power_iterative(a, n):
    result = 1
    for i in range(n):
        result *= a
    return result

a = int(input("Enter base: "))
n = int(input("Enter exponent: "))

if n < 0:
    print("Enter a non-negative exponent")
else:
    print("Recursive Power:", power_recursive(a, n))
    print("Iterative Power:", power_iterative(a, n))