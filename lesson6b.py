# accessing the function in the module

# method 1
# using import to access the function
import lesson6a
# access the function
lesson6a.addition()
lesson6a.subtraction()
lesson6a.multiplication()       

# method 2
# using from to access the functions
from lesson6a import addition, subtraction, multiplication
# accessing the functions
addition()
subtraction()
multiplication()