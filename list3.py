list1 = ["shoe", "bananab", "cat", "star"]
print(list1)
Ctr = 0
lst = []
for i in list1:
    if len(i) > 1 and i[0] == i[-1]:
        print(i)
        Ctr += 1
        lst.append(i)
print("Number of strings with same first and last character:", Ctr)
print("Strings with same first and last character:", lst)


