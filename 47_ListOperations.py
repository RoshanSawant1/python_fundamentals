list = ["apple", "banana", "orange"]
print(list[0])  
print(list[-1]) 

n = [10, 20, 30, 40, 50, 60]
print(n[1:4])   
print(n[::2])   # Output: [10, 30, 50] (every second element)

n.append("Number")
print(n)

print(n[::-1]) #reverse a list

second = [70,80,90,100]
print("extend method")
n.extend(second)
print(n)
n.remove('Number')
print("After removing element in list")
print(n)
print("Insert method") #
n.insert(5,125)
print(n)
# n.remove(126) # value error when element is not in list
print("Pop method")
n.pop(5)
print(n)
print("Sort method") #gives acending order list
a = [50,10,90,40,20,30]
a.sort()
print(a)
print("reverse method")
a.reverse()
print(a)
print("index method")
valueIndex = a.index(40)
print(valueIndex)
list2 = [56, 20, 58, 20, 56]
print("count method")
print(list2.count(20))
print("clear method")
list2.clear()
print(list2)
print("copy method")
# newList = []
newList = n.copy()
print(newList)