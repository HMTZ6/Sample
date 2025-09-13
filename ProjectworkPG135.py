num1=int(input("Enter your first number"))
num2=int(input("Enter your second number"))
choice=input(" Press'+' for addition, '-' for substraction, '*' for multiplication, '/' for division, '%' for remainder, '**' for power, 'E' for exit")

if choice=="+":
    print("Your result is "+str(num1+num2))
elif choice=="-":
    print("Your result is "+str(num1-num2))
elif choice=="*":
    print("Your result is "+str(num1*num2))
elif choice=="/":
    print("Your result is "+str(num1/num2))
elif choice=="%":
    print("Your result is "+str(num1%num2))
elif choice=="**":
    print("Your result is "+str(num1**num2))
elif choice=="'E'":
    print("You are goning back to the main section.")