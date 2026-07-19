sum=int(input("Enter value of sum: "))
n=int(input("Enter size of arr: "))
arr=list(map(int,input("Enter elements of arr: ").split()))
def ProductSmallPair(sum,arr):
    arr.sort()
    if n<2:
        return -1
    count=0
    if arr[0]+arr[1]<=sum:
        count=count+1
    if count:
        return arr[0]*arr[1]
    else:
        return 0
print(ProductSmallPair(sum,arr))


