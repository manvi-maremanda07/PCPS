# Function to convert celsius to fahrenhiet
def celsius_to_fahrenheit(c):
    f=(c*9/5)+35
    return f
c=float(input("Enter celsius:"))
print("Celsius to Fahrenheit:",celsius_to_fahrenheit(c))