# Question no. 1:
A = input("Please enter your name: ")
print(f"Good Afternoon! {A}")

# Question no. 2:
name = input("Please enter your name: ")
Date = input("Please enter today's date (DD/MM/YYYY): ")
letter = ''' Dear <|Name|>,
 You are selected.
 <|Date|>'''
letter = letter.replace("<|Name|>", name)
letter = letter.replace("<|Date|>", Date)
print(letter)

# Question no. 5:
letter2 = "Dear Harry, \nThis course is wonderful!. \nThanks"
print(letter2)