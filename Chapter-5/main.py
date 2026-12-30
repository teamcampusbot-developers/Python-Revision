# Question no. 1:
Words = {"No do Gyara": "To run away",
         "Gayi bhes paani mein": "It's all gone",
         "Tasveer": "Picture"}
A = input("Please enter a Hindi Word for which you want to get the meaning: ")
print(f"The meaning of the word {A} is: {Words.get(A)}")

# Question no. 2:
s = set()
a = int(input("Enter the first Number: "))
s.add(a)
b = int(input("Enter the Second Number: "))
s.add(b)
c = int(input("Enter the Third Number: "))
s.add(c)
d = int(input("Enter the Fourth Number: "))
s.add(d)
e = int(input("Enter the Fifth Number: "))
s.add(e)
f = int(input("Enter the Sixth Number: "))
s.add(f)
g = int(input("Enter the Seventh Number: "))
s.add(g)
h = int(input("Enter the Eighth Number: "))
s.add(h)

print(s)