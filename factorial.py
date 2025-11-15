def factorial(x):
    if x == 0 or x == 1:
        return 1
    else:
        return factorial(x-1) * x

num = int(input("Enter the number"))
print("Factorial of",num,"is",factorial(num))