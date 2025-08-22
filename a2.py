try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    result = num1/num2
    print("Result is : ", result)

except ZeroDivisionError:
    print("Division by zero is not allowed")   
except ValueError:
    print("Please enter numerical value")   

except:
    print("Some other error Occured")   
finally:
    print("I will execute no matter What happens")       