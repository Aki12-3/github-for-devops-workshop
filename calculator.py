num1 = int(input("enter the first number : "))
num2 = int(input("enter the second number : "))

choice = input("+, -, *, /, % : ")
if choice == "+":
    print("the sum of number is : ", num1+num2)
elif choice == "-":
    print("the substraction of the numbers are : ", num1 - num2)
elif choice == "*":
    print("the multiplication of the numbers are : ", num1 * num2)
elif choice == "%":
    print("the remender is : ", num1 % num2)
elif choice == "/":
    print("the division of the number is : ", num1 / num2)  
     
else:
    print("Invalid numbers")