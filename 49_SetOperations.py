s1 = {1,2,3}
s2 = {3,4,5}
unionSet = s1.union(s2)
print(unionSet) # prints unique values
print(s1 | s2)

intersection = s1.intersection(s2)
print(intersection) # prints common values
print(s1 & s2)

difference = s1.difference(s2)
print(difference) # prints element in first set which are not in second set