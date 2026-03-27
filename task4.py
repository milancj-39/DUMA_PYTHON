
#elif statements

number = int(input("Enter number:"))
if number % 3 == 0 and number % 5 == 0:
    print("fizzbuzz")

# if condition 1
elif number % 5 == 0:
    print("buzz")
# if condition 2
elif number % 3 == 0:
    print("fizz")
else:
    print(number)

