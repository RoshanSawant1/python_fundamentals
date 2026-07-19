n=int(input("Enter value of n: "))
m=int(input("Enter value of m: "))
def differenceofSum(n,m):
    sum1=0
    sum2=0
    for i in range(1,m+1):
        if i%n==0:
            sum1=sum1+i
        else:
            sum2=sum2+i
    print(sum2-sum1)
differenceofSum(n,m)