# nested if statements in python
age = int(input("Enter your age: "))
weight = int(input("Enter your weight: "))

# if condition 1
if age >= 15 :
    #if condition 2 
    if weight >= 50:
        print("you can donate")
    else:
        print("You are underweight")
else:
    print("Your underage")