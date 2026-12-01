##count the number of digits in a number.
num = 76859
count = 0
while num > 0:
    num = num//10
    count+=1
print(count)
