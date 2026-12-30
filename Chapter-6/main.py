# Question no. 1:
A = int(input("Enter the First Number: "))
B = int(input("Enter the Second Number: "))
C = int(input("Enter the Third Number: "))
D = int(input("Enter the Fourth Number: "))

if(A>B and A>C and A>D):
    print(f"The greatest number is: {A}")

else:
    if(B>C and B>D):
     print(f"The greatest number is: {B}")   
    else:
       if(C>D):
          print(f"The greatest number is: {C}") 
       
       else:
          print(f"The greatest number is: {D}") 
    
# Question no. 4:
UName = input("Please enter the UserName: ")
if(len(UName) <= 10):
   print("The username contains less than 10 characters.")
else:
   print("The username contains more than 10 characters.")