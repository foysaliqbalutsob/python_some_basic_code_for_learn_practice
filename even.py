num = [1,2,3,4,5,6,7,8,9,10]

length = len(num);
print(length);
for i in range(length):
    if num[i] %2 ==0:
        print(num[i],"even Number")

    else:
        print(num[i],"odd Number")    