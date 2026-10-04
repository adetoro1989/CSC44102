total_number = 0
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if not user_input: 
        break
    total_number = total_number + int(user_input)

print(f"The total sum of the numbers entered is: {total_number}")