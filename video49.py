# topic File I/O in Python

# Note 1 : File I/O (Input/Output) in Python refers to the process of reading from and writing to files. 
# Python provides built-in functions and methods to handle file operations, allowing you to work with 
# different types of files, such as text files, binary files, and more.

#Note 2: File can be opend in read, write, append and read/write mode.

f1=open('video49a.txt','r')
text=f1.read()  # This will read the entire content of the file 'video49a.txt' and store it in the variable 'text'.
print(text)  # This will print the content of the variable 'text', which contains the
f1.close()  # This will close the file 'video49a.txt' after reading its content, freeing up system resources.

f2=open('video49b.txt','w')  # This will open the file 'video49b.txt' in write mode. If the file does not exist, it will be created.
f2.write("This is a sample text written to the file 'video49b.txt'.")  # This will write the specified text to the file 'video49b.txt'.

# Note 3: append mode is used to add new content to an existing file without overwriting its current content.
f3=open('video49b.txt','a')
f3.write("\nThis line is appended to the file 'video49b.txt'.")  # This will append the specified text to the end of the file 'video49b.txt'.

#Note 4: rt mode is used to read the content of a file in text mode, while rb mode is used to read the content of a file in binary mode.

#Note 5L: 'with' statement is used to automatically manage the opening and closing of files, ensuring that the file is properly closed after its block of code is executed.

with open('video49c.txt','w') as f4:  # This will open the file 'video49c.txt' in write mode using the 'with' statement.
    f4.write("This is a sample text written to the file 'video49c.txt' using the 'with' statement.")  # This will write the specified text to the file 'video49c.txt'.





