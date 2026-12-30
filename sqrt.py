list1  = [2,3,4,6,7,8,10]
square = []

for i in list1:
    square.append(i**2)
print(square)

for i in square:
    if i % 2 == 0:
        print("Even number:", i)
    else:
        print("Odd number:", i)

