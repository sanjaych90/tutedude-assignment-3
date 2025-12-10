def factorial(num):
    """
    Calculates the factorial of a given number using recursion
    :param num: int - Whole number
    :return: int: Factorial of num
    """
    if num == 0:
        return 1
    else:
        return num * factorial(num-1)


def fact_using_for(num):
    """
    Calculates the factorial of a given number using for loop
    :param num: int - Whole number
    :return: int: Factorial of num
    """
    fact = 1
    for i in range(1, num+1):
        fact *= i
    return fact


def int_check(num):
    """
    Checks if the given input is a whole number
    :param num: str - User input
    :return: bool - True if input is a whole number, else False
    """
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    for i in num:
        if i not in numbers:
            print("Invalid input")
            return False
    return True


valid_input = False     #Flag variable to check input validity
n = 0                   #Initialize input variable
while not valid_input:  #Loop to prompt user for valid input - whole number
    n = input('Enter a whole number: ')
    if int_check(n):
        valid_input = True
        n = int(n)

factorial_using_rec = factorial(n)
factorial_using_for = fact_using_for(n)
factorial_using_lambda = lambda x: 1 if x == 0 else x*factorial_using_lambda(x-1)
print(f"Factorial of {n} calculated using recursion is: {factorial_using_rec}")
print(f"Factorial of {n} calculated using for loop is: {factorial_using_for}")
print(f"Factorial of {n} calculated using lambda is: {factorial_using_lambda(n)}")