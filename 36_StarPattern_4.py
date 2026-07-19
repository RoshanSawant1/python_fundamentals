count = 1
for i in range(6,0,-1):
    for j in range(i):
        print("*", end=" ")
    print("")
    print(count * "  ", end ="")
    count = count + 1