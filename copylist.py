thislist = ["apple", "banana","mango"];
mylist = thislist.copy();
print(mylist);

list2 = ["a","b","c","d"];
list = list2+ thislist;
print(list);


list1 = [1,2,3,4]

for x in list2:
    list1.append(x)
print(list1)    

print(list1.extend(list2))
