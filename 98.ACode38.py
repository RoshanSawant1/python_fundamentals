s=input("Enter string: ")
# s="saveChangesInTheEditor"
for i in s:
    if i.islower():
        print(i.upper(),end="")
    elif i.isupper():
        print()
        print(i.lower(),end="")