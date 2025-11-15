def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    return x/y

print("Welcome to Calculator.\n\n")
choice = int(input("Choose your operation\n1.Addition\n2.Substaction\n3.multiplication\n4.Divison"))
num1 = int(input("Enter your first number"))
num2 = int(input("Enter your last number"))

if choice == 1:
    print(num1 ,"+",num2,"=",add(num1,num2))
elif choice == 2:
    print(num1 ,"-",num2,"=",sub(num1,num2))
elif choice == 3:
    print(num1 ,"*",num2,"=",mul(num1,num2))
elif choice == 4:
    print(num1 ,"/",num2,"=",div(num1,num2))

else:
    print("Incoort option")