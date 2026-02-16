


def calculator (num1,operator,num2):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 != 0:
           return num1/num2
        else:
                   return "error:division by zero!"
    else:
            return "error:invalid operator!"


if __name__ == "__main__":
    print("simple calculator")
    print("operators: +, -, *, /, //")


try:
    num1 =float(input("enter first number:"
     ))
    operator =input("enter operator:")
    num2 = float(input("enter second number:"
))
    result = calculator(num1,operator,num2)
    print(f"result:{result}")
except ValueError:
    print("error:please enter valid number")
