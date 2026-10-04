vowels = ["a", "e", "i", "o", "u"]
def task11():
    letter = input("Enter a letter: ")
    if letter.lower() or letter.upper() in vowels:
        print(f"{letter} is a vowel.")
    else:
        print(f"{letter} is a consonant.")

task11()