n = int(input("Enter a number: "))
s = 0
temp = n

while temp > 0:
    digit = temp % 10
    s = s + digit ** len(str(n))
    temp = temp // 10

if s == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")