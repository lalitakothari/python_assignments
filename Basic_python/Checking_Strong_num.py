#check whether a number is Strong number or not
num = int(input("enter a number :"))

temp = num
strongnum=0
total =0

while temp > 0 :
    
    digit=temp%10
    fact =1
    
    for i in range(1,digit+1):
        fact = fact*i
    strongnum += fact
    temp = temp//10
    
if strongnum == num :
    print("strong number ")
else :
    print("not a strong number ")

print(num)
print(strongnum)
        
