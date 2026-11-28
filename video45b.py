def welcome():
    print("Welcome to the program!")

print(__name__)  # This will print the name of the module, which is "video45b" when imported.
if "__name__" == "__main__":
    welcome()  # This will call the welcome function only if the module is run directly, not when imported.