# Question no. 1:
def great(a, b, c):
    if(a>b and a>c):
        return a
    else:
        if(b>c):
            return b
        else:
            return c

a = int(input("Enter the First number: "))
b = int(input("Enter the Second number: "))    
c = int(input("Enter the Third number: "))    

G_NUM = great(a,b,c)
print(f"The greatest number among {a}, {b} and {c} is: {G_NUM}")

# Question no. 2:
def Convert(c):
    f = (c * (9/5)) + 32
    return f
cel = float(input("Enter the temparature in Celcius: "))
fah = Convert(cel)
print(f"The temperature in fahrenheit is: {fah}")