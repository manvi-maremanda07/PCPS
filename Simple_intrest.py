# Function to calculate simple interest
def simple_interest(P,T,R):
    return P*T*R//100
P=int(input("Enter P value:"))
T=int(input("Enter T value:"))
R=int(input("Enter R value:"))
print("Simple interest:",simple_interest(P,T,R))