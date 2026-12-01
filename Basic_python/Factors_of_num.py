num = int(input("enter a number :"))
print("all the factors of",n)
for i in range(1,num+1):
    if num % i == 0:
        print(i)
