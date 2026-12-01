## number and print its reverse.
## calculate the sum of digits of a number.
num = 123491
rev =0
while num > 0 :
    digit = num%10
    num = num // 10
    rev = rev*10+digit
print(rev)
