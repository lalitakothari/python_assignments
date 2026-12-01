## calculate the sum of digits of a number.
num = 123491
count=0
sum1= 0
while num > 0 :
    digit = num%10
    count+=1
    sum1 += digit
    num = num//10
print(sum1)
