thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print("This output length of list",len(thislist))
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")
else:
  print("No, 'apple' is not in the fruits list")
print(thislist[2:5])
thislist[1:3] = ["blackcurrant", "watermelon"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)
print("This output after change",thislist)
print("This out with index" , thislist[0])
thislist.append("orange")
print("This output after append",thislist)
thislist.insert(1,"grape")
print("This output after insert",thislist)
thislist.remove("banana")
print("This output after remove",thislist)
thislist.pop()
print("This output after pop",thislist)
del thislist[0]
print("This output after delete",thislist)
thislist.clear()
print("This output after clear",thislist)
