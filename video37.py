def func1():
    try:
        a = int(input("Enter a number: "))
        print(f"Multiplication table for {a} is:")

        for i in range(1, 11):
            print(f"{a} x {i} = {a*i}")

    except ValueError:
        print("Invalid input! Please enter a valid integer.")
        return 0

    finally:
        print("Multiplication is completed")
        print("Some Lines of Code")

    print("Dekho error nahi aayega")


x = func1()
print(x)