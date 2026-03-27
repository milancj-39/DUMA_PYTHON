# for loop
for number in range(1, 51, 1):
  if number % 2 == 0 and number % 7 == 0:
    print("even lucky")
  elif number % 2 == 0:
    print("even")
  elif number % 7 == 0:
    print("lucky")
  else:
    print(number)
