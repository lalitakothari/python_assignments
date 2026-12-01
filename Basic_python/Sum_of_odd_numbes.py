##sum of all odd numbers between 1 to n
n =int(input("Enter a number :"))
i= 1
sum1= 0
while i <= n :
    sum1 += i
    print(i,end="  ")
    i+=2
print("sum of all odd numbers from 1 to",n,":",sum1)
