# topic: seek(), tell() and other function

#Note 1: seek() method is used to change the file pointer position. It takes two arguments, the first argument is the 
# offset and the second argument is the reference point. The reference point can be 0 (beginning of the file), 1 
# (current position) or 2 (end of the file). The default value of the second argument is 0.

with open('video51.txt','r') as f:
    print(type(f)) # this will print the type of the file object
    f.seek(10) # this will move the file pointer to the 10th byte from the beginning of the file
    data=f.read(5) # this will read 5 bytes from the current position of the file pointer
    print(data) # this will print the data read from the file
    print("\n\n")
    print(f.tell()) # this will print the current position of the file pointer


#Note 2: tell() method is used to get the current position of the file pointer. It returns an integer representing the 
# position of the file pointer.


#Note 3: truncate() method is used to truncate the file to a specified size. It takes one argument, the size to which 
# the file should be truncated. If the size is not specified, it will truncate the file to the current position

print("\n\n")
print("Example 3")
with open('video51a.txt','w') as f1:
    f1.write("Hello Rakhi Bisht")
    f1.truncate(5) # this will truncate the file to 5 bytes

with open('video51a.txt','r') as f2:
    data=f2.read() # this will read the whole file
    print(data) # this will print the data read from the file



