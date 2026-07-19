str=input("Enter any string: ")
ch1=input("Enter value of ch1: ")
ch2=input("Enter value of ch2: ")
def ReplaceCharacter(str,ch1,ch2):
    result=""
    if str!=None:
        result=str.replace(ch1,"*").replace(ch2,ch1).replace("*",ch2)
        return result
    return "Null"
print(ReplaceCharacter(str,ch1,ch2))