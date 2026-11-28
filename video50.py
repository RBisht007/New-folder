# Topic : read(),readline() and other file methods

# Example 1: Reading a file line by line
f=open('video50.txt','r')

while True: 
    line=f.readline() # this will read one line at a time from the file
    if not line: # if line is empty (end of file)
        break  
    print(line)

f.close()

print("\n\n")
# Example 2
print("Example 2")
f1=open('video50a.txt','r')
i=0
while True:
    i=i+1
    line=f1.readline()
    if not line:
        break
    m1=int(line.split(",")[0]) # this will split the line by comma and take the first part
    m2=int(line.split(",")[1]) # this will split the line by comma and take the second part
    m3=int(line.split(",")[2]) # this will split the line by comma and take the third part

    print(f"Marks of student {i} in Mathematics is {m1}")
    print(f"Marks of student {i} in Science is {m2}")
    print(f"Marks of student {i} in English is {m3}")

    print(line) # this will print the whole line read from the file

print("\n\n")
# Example 3

f2=open('video50b.txt','w') # this will open the file in write mode, if file does not exist it will create a new file
lines=['line1\n','line2\n','line3\n'] # this is a list of lines to be written to the file
f2.writelines(lines) # this will write the list of lines to the file
f2.close() # this will close the file

#Note1  writelines() method does not add newline character at the end of each line, so we have to add it manually
#  in the list of lines.



