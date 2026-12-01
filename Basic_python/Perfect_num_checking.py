#a number is perfect number or not
num = int(input("enter a number :"))
print("all the factors of",num)
perfectnum = 0
if num > 0 :
    for i in range(1,num):
        if num % i == 0:
            print(i)
            perfectnum += i
if perfectnum == num :
    print("Perfect number")
else :
    print("Not a perfect number")
