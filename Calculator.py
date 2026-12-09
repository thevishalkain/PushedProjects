#Function to create a simple calculator
def calculator():

#Display the calculator menu
    print("Simple Calculator")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")

#Ask the user to select an operation
    choice = input("Enter your choice (1-4): ")

#Take two numbers as input from the user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

#Performing calculation for all choices
    if choice == '1':
        print("Result:" , num1 + num2)
    elif choice == '2':
        print("Result:" , num1 - num2)
    elif choice == '3':
        print("Result:" , num1 * num2)
    elif choice == '4':

#Check weather the second number is not zero
        if num2 != 0:
            print("Result:" , num1 / num2)

#Display an error if the number is zero
        else:
            print("Error! Cannot divide by zero.")

#Message for an invalid choice
    else:
        print("Invalid Choice!")

#Call the calculator function to execute the program
calculator()