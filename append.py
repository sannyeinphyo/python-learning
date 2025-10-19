thislist = ["apple", "banana", "cherry"]
xz = []
for x in thislist:
    print("This output before append",x)
    if 'a' in x:
        xz.append(x)
print("This output after append",xz)
