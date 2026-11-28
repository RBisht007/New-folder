# Topic Local and Global Variables in Python
# In Python, variables can be classified as local or global based on their scope and where they are 
# defined. Local variables are defined within a function and can only be accessed within that function, 
# while global variables are defined outside of any function and can be accessed from anywhere in the 
# code.

x=4
print("Global variable x:", x)  # This will print the value of the global variable x.

def hello():
    x=5
    print("Local variable x:", x)  # This will print the value of the local variable x defined within the function hello().
    print("Global variable x:", globals()['x'])  # This will print the value of the global variable x.

print(f"Global variable x {x}") # This will print the value of the global variable x.
hello()  # This will call the function hello() and execute its code, printing the local and global variable values.
x=5  #This will change the value of the global variable x to 5. 
print(f"Global variable x {x}") # This will print the updated value of the global variable x after it has been changed to 5.

# Note1 :local variable x is only accessible within the function hello(), while the global variable x 
# can be accessed and modified from anywhere in the code.

# global keyword is used to declare a variable as global within a function, allowing you to modify the value of a global variable from within that function.

             
#This will create a global variable a with the value 10.

a=10 
def my_function():
    global a  # This will declare the variable a as global within the function my_function().
    a=20  # This will change the value of the global variable a to 20.
    print("Value of a inside the function:", a)  # This will print the updated value of the global variable a.

my_function()  # This will call the function my_function() and execute its code, printing the updated value of the global variable a.   
print("Value of a outside the function:", a)  # This will print the updated value of the global variable a after it has been changed to 20.

# note2: in python a variable declared global can be accessed and modified from anywhere in the code, while a local variable can only be accessed within the function where it is defined.

