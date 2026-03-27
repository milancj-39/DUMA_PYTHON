# functions and parameters in python

#function 1
def greet(name):
    print("Hi")
    print("Good Morning", name)
greet("John")

# reusing the function
greet("Jane")

# function 2
def add(num1, num2):
    answer = num1 + num2
    print(answer)
add(89, 20)
# reusing
add(100, 10)

# function 3
def multiplication(num1, num2):
    answer = num1 * num2
    print(answer)
multiplication(30, 5)

#function 3
def subtraction(num1, num2):
    answer = num1 - num2
    print(answer)
subtraction(85, 50)

#function 4
def division(num1, num2):
    answer = num1 / num2
    print(answer)
division(50, 2) 