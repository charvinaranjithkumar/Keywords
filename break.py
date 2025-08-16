a = input("Enter a word of your choice: ")
for i in a:
    if i.lower() == 'a': 
        print("Alphabet 'a' is found in the string.")
        break
else:
    print("Alphabet 'a' is not found in the string.")
