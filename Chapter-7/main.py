# # Question no. 1:
# A = int(input("Enter the number to print its Multiplication Table: "))
# print(f"The Multiplication table of {A} is as follows: ")
# for i in range(1,11):
#     print(f"{A} x {i} = {(A*i)}")

# # Question no. 10:
# B = int(input("Enter the number to print its Multiplication Table: "))
# print(f"The Multiplication table of {B} in reverse order is as follows: ")
# for i in range(10,0,-1):
#     print(f"{B} x {i} = {(B*i)}")

# Question no. 4:
num = int(input("Enter a number to find if it is prime or not: "))
C = 0
for i in range(2, num):
    if (num % i) == 0:
        C = 1
        break

if (C != 0):
    print(f"The number {num} is not a prime number.")
else:
    print(f"The number {num} is a prime number.")