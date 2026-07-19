num = input("Enter a number \n")
count = 0
for i in num :
    count = count + 1
n1 = 0 
n2 = 1
while (True) :
    res = n1 + n2
    if n1 == count :
        print("number is fibonacci number")
        break
    elif (n1 > int(count)) :
        print("number is not fibonacci number")
        break 
    n1 = n2 
    n2 = res 
