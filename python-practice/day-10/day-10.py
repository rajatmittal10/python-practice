# function with outputs
# def formatted_name(f_name,l_name):
# #   print(f_name.title())
# #   print(l_name.title())
# # formatted_name(f_name="john",l_name="DOE")
#  formatted_f_name= f_name.title()
#  formatted_l_name=l_name.title()
#  # print(f"{formatted_f_name}{formatted_l_name}")
#  return f"{formatted_f_name} {formatted_l_name}"
# print(formatted_name(f_name="john",l_name="dOE"))
#
# def function_1(text):
#     return text+text
#
#
# def function_2(text):
#     return text.title()
# output=function_2(function_1("hello"))
# print(output)


# calculator_project:


def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiplication(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2
my_function=add
# print(my_function(2,4))
# my_favourite_function=subtract
# print(my_favourite_function(2,1))
# my_function=multiplication
# print(my_function(4,2))
# my_function=divide
# print(my_function(2,1))


operation={
    "+":add,
    "-":subtract,
    "*":multiplication,
    "/":divide,
}

# print(operation["*"](n1,n2))
logo = r"""
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""
print(logo)
should_accumulate = True
print("welcome to the calculator")



first_number = float(input("Enter the first number:\n"))

while should_accumulate:
    for symbol in operation:
        print(symbol)

    operation_symbol = input("Enter the symbol:\n")
    second_number = float(input("Enter the second number:\n"))
    answer = operation[operation_symbol](first_number, second_number)
    print(f"{first_number} {operation_symbol} {second_number} = {answer}")

    choice = input(f'Tap "yes" to continue with {answer} or tap "no" to start a new calculation:\n').lower()

    if choice == "yes":
        first_number = answer
    else:
        should_accumulate = False
        print("\n" * 20)
