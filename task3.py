def comp(a, b):
    return a > b
try:
    a = float(input("Enter the value of a: "))
    b = float(input("Enter the value of b: "))
    print(comp(a, b))
except ValueError:
    print("Please enter valid numbers.")
except Exception as e:
    print(f"An error occurred: {e}")