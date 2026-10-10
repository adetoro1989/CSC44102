# As a list
emails_list = ["bob@gmail.com", "carol@gmail.com", "eve@gmail.com"]

# As a dictionary
emails_dict = {
    'Bob': "bob@gmail.com",
    'Carol': "carol@gmail.com",
    'Eve': "eve@gmail.com",
}
#print(emails_list[1])
for key in emails_dict.keys():
  if key == 'Carol':
    print(f"The value of {key}'s email is {emails_dict[key]}")

#Prints out all the values of the Keys by looping through the dictionary
for key in emails_dict.keys():
  print(f"{key}'s email address is {emails_dict[key]}.")


   