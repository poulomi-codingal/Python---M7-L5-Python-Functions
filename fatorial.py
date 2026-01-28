def recur_factorial(n):
    if n == 1:
        return n
    else:
        return n*recur_factorial(n-1)
    
num = int(input("Enter a number : "))

if num < 0:
    print("No Fatorial ...")
elif num == 0:
    print("Factorial : 1")
else:
    print("Factorial is ", recur_factorial(num))