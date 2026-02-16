try:
    num1, num2=eval(int(input("Enter two numbers, seprated by a comma in form x,y:  ")))
    result=num1/num2
    print("Result is", result)

#using multiple except blocks for different types of errors

except ZeroDivisionError:
    print("Division by zero is error!!")

except SyntaxError:
    print("Comma is missing. Enter numbers seperated by commas in form x,y")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what")
