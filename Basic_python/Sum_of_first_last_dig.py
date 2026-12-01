##sum of first and last digit of a number.

##first and last digit of a number.
num = 234911
last = num % 10 
while num > 0 :
    first = num%10
    num = num//10
print("first :",first)
print("last :",last)
print("sum of first and last :",first+last)
