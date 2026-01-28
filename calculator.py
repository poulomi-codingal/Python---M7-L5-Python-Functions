def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    return x/y

num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter Number 2 : "))

print("sum", add(num1,num2))
print("substraction", sub(num1,num2))
print("Muktiplication ", mul(num1,num2))
print("Quotient", div(num1,num2))