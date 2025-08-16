a = int(input("Enter the upper limit (a): "))
b = int(input("Enter the divisor (b): "))

for i in range(a):
    if i % b == 0 and i != 0:
        break
    else:
        print(i)
