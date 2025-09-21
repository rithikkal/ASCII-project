# you enter in a character
char = input("Enter a character: ")

# check if the character entered is only 1 (singular)
if len(char) == 1:
    print(f"The ASCII value of '{char}' is {ord(char)}")
else:
    print("Please enter a single character only.")