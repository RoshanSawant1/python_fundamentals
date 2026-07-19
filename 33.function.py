def findmean(a,b):
    mean=(a*b)/(a+b)
    print(mean)

def greater(a,b):
    if(a>b):
        print("First number is greater")
    elif(a==b):
        print("both numbers are same")
    else:
        print("Second number is greater")

a=8
b=9
greater(a,b)
findmean(a,b)

c=20
d=10
greater(c,d)
findmean(c,d)

e=54
f=54
greater(e,f)
findmean(e,f)

x=int(input("Enter first number: "))
y=int(input("Enter second number: "))
greater(x,y)
findmean(x,y)

greater(60,70)
findmean(60,70)
