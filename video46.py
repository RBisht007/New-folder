# Topic : OS module in Python
# The OS module in Python provides a way of using operating system dependent functionality like reading or writing to the file system,
#  managing directories, and interacting with the environment variables. It allows you to perform various tasks related to the 
# operating system, such as creating, deleting, and navigating directories, working with files, and retrieving information about 
# the system.

import os

if (not os.path.exists("new_folder")): 
    os.mkdir("new_folder")  # This will create a new directory named "new_folder" in the current working directory.

for i in range(0,5):
    os.mkdir(f"new_folder/Day{i}") # This will create multiple directories named "Day0", "Day1", ..., "Day4".
    



