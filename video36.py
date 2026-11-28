
# try:
#     a = int(input("Enter a number: "))
#     print(f"Multiplication table for {a} is:")

#     for i in range(1, 11):
#         print(f"{a} x {i} = {a*i}")

# except Exception as e:
#     print(f"An error occurred: {e}")

# print("Multiplication is completed")
# print("Some Lines of Code")

# ******MULTIPLE EXCEPT BLOCKS******

try:
    num = int(input("Enter a number: "))
    a=[6,5]
    print(a[num])
except ValueError:
    print("Number enytered is not an integer")

except IndexError:
    print("Index out of range")

except Exception as e:
    print(f"An error occurred: {e}")
    




