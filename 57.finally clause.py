try:
    a=int(input("Enter index value: "))
    main=[5,6,4,8]
    print(main[a])
except:
    print("Invalid Index")
finally:
    print("I will always executed")

print("Part B")

try:
    a=int(input("Enter index value: "))
    main=[5,6,4,8]
    print(main[a])
except:
    print("Invalid Index")

print("I will always executed")

print("Part C")

def func():
    try:
        a=int(input("Enter index value: "))
        main=[5,6,4,8]
        print(main[a])
        return 1
    except:
        print("Invalid Index")
        return 0
    finally:
        print("I will always executed")
func()


print("Part D")

def func1():
    try:
        a=int(input("Enter index value: "))
        main=[5,6,4,8]
        print(main[a])
        return 1
    except:
        print("Invalid Index")
        return 0
    print("I will always executed")
func1()