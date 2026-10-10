contact = {
    'bob': "ilovebunnies.com",
    'alice': "ilovecats.com",
    'charlie': "ilovebirds.com",
    'david': "iloveturtles.com",
    'frank': "ilovetigers.com",
}
#b = input("Enter the name of the contact you want to look up: ")
#if b in contact:
#    print(f"{b}'s email address is {contact[b]}.")

for key in contact.keys():
    if key == 'bob':
        print(f"{key}'s email address is {contact[key]}.")
    
for value in contact.values():
    if value == 'ilovebirds.com':
        print(f"The email address {value} belongs to charlie.")

a = contact.items()

print(a)      