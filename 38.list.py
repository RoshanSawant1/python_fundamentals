l=[2,5,6,8,95,45,"Roshan",True,54,98.25,45,78,23,21]
print(l)
print(l[0])
print(l[2])
print(l[3])
print(l[4])
print(l[5])

print(l[-1],"\n")

print(l[-2] )
print(l[len(l)-2])
print(l[6-2])
print(l[4],"\n")

print(l[-3])
print(l[-4])
print(l[-5])
print(l[-6])

print("Part 4")
print(l[:])
print(l[2:])
print(l[2:-2])
print(l[1:-1:2])




if 6 in l:
    print("yes")
else:
    print("no")

if "Ro" in "Roshan":
    print("yes")
else:
    print("no")

if "want" in "wandar":
    print("yes")
else:
    print("no")

# This all same things applys for the strings as well