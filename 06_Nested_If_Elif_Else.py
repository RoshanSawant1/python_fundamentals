num = int(input("Enter a number: "))
if(num>0):
    print("This is positive number")
    if(num/2==0):
        print("This is Positive number and Even number")
    else:
        print("This is Positive number and Odd number")
elif(num<0):
    print("This is negative number")
    if(num/2==0):
        print("This is Negative number and Even number")
    else:
        print("This is Negative number and Odd number")
else:
    print("Number is zero")
    