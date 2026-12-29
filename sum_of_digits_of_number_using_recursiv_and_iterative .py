# Recursive approach
def sum_recursive(n):
    if n == 0:
        return 0
    return n % 10 + sum_recursive(n // 10)

# Iterative approach
def sum_iterative(n):
    total = 0
    while n > 0:
        total += n % 10
        n = n // 10
    return total

n = abs(int(input("Enter a number: ")))

print("Recursive Sum:", sum_recursive(n))
print("Iterative Sum:", sum_iterative(n))