#map
num = [1, 2, 3 ]
l = list(map(lambda x:x * 10,num))
print(l)


# filter
marks = [35, 80, 45, 90, 25, 75, 60]
l = list(filter(lambda x : x >= 60, marks))
print(l)