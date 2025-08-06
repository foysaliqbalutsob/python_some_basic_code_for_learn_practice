
# txt = "Hajee Mohammad Danesh science and technology university"
# print(txt)

# x = len(txt)
# print(x)

# a = txt.count("a")

# print("a = ",a)

# e= txt.count("e")

# print("e = ",e)

# i= txt.count("i")

# print("i = ",i)

# o= txt.count("o")

# print("o = ",o)

# u= txt.count("u")

# print("u = ",u)

# print("total number of vowel:", a+e+i+o+u)

# list = [ "foysal", "aziz" ,"shemanto" ,"asikur","deb","enon"]
# print(len(list))

# i = 0;
# while i<len(list):
#     print(list[i])
#     i = i+1;

fruits = ["apple", "banana","Orange", "zam","Painaple" ,"cherry","mango"]; 
# newlist = [];
# for x in fruits:
#     if "c" in x:
#         newlist.append(x)
# print(newlist)        

# using conperihension

# newlist = [for x in fruits "a in x"];

fruits.sort()
print(fruits);


number =["1","5","10","3", "8","11","4","20","9"];
number.sort(reverse = True);
print(number);

number.reverse();
print(number);

fruits.sort(key=str.lower)
print(fruits)

