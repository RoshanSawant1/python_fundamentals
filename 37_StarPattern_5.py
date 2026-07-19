count = 9
for i in range(1,20,2):
    for j in range(count):
        print(" ", end="")
    count -= 1
    print("*"*i)