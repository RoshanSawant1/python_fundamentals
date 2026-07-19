# Tuples are immutable i.e we can not chnage tuples
# but we can convert the tuple into the list and change the list or can do operations 
# and again convert that list to tuples

tup=(52,896,"Germany","India","England")
print(type(tup))
temp=list(tup)
print(type(temp))
print(temp)

temp.append("Russia")
print(temp)

temp.pop(2)
temp[0]="Finland"

tup=tuple(temp)

print(tup)

print(tup.count(896))

print(tup[2])
