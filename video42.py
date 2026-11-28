# "Topic: Enumerate Function in Python"
# enumerate() is a built-in function in Python that allows you to iterate over an iterable (like a list, tuple, or string) while
#  keeping track of the index of the current item. It returns an enumerate object, which can be converted into a list or 
# used directly in a loop.

fruits=["apple","banana","cherry"]

for index,fruit in enumerate(fruits):
    print(f" INDEX: {index}, FRUIT: {fruit}")
    if(index==3):
        print("Rakhi is a good girl")
