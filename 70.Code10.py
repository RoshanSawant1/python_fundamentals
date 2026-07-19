num1=(input("Enter value of Num1: "))
num2=(input("Enter value of Num2: "))
def NumberOfCarries(num1,num2):
    if len(num1)<=len(num2):
        l=len(num1)-1
    else:
        l=len(num2)-1
    count=0
    num3=0
    carry=0
    for i in range(l+1):
        num3=int(num1[l-i])+int(num2[l-i])+carry
        if len(str(num3))>1:
            count=count+1
            carry=1
        else:
            carry=0
    return count
print(NumberOfCarries(num1,num2))
        
         
        