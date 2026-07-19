l=[45,25,11,85,2,6,9,12,25]
print(l)

# Append Method
l.append(7)
print(l)

# Sort Method
l.sort()
print(l)

# Sort in reverse order
l.sort(reverse=True)
print(l)

# printing index value of number
print(l.index(12)) # it is considering above list

# Count Method
print(l.count(25))

# Copy Method
m=l.copy
print(l)

# insert Method
l.insert(1,8999)
print(l)

# Concatinate Method
m=[1000,2000,5000]
k=l+m
print(k)

# Extend Method
m=[400,600,900]
l.extend(m)
print(l)

# to remove duplicate values
t=list(set(l))
print(t)