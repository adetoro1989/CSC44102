#The program is designed to calculate the amount each person owes when splitting a bill among a group of people. 
# It prompts the user to input the total bill amount and the number of people sharing the bill. 
# The program then calculates and displays how much each person owes, rounding the result to two decimal places.
#The try and Except block handles potential errors that may arise during user input or calculations.
try:
  bill = float(input("enter total amount of bill: "))
  number_of_people = int(input("Enter the total number of people: "))
  each_person_owes = round(bill/number_of_people,2)
  print(f"Each person owes ${each_person_owes}")
except ValueError:
  print("Please enter valid numbers.")
except ZeroDivisionError:
  print("Error: The number of people cannot be zero.")
except Exception as e:
  print(f"An unexpected error occurred: {e}")