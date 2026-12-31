# Factorial Question:
A = int(input("Enter a number to get it's factorial: "))
fac = 1
for i in range(1,(A+1)):
    fac = fac * i

print(f"The factorial of the number {A} is: {fac}")