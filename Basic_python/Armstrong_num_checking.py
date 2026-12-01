#A number is an Armstrong number or not.
num = 153
temp = num
digits = len(str(num))
total = 0
while temp > 0 :
    digit=temp%10
    total=total+digit**digits
    temp=temp//10 
if total==num :
    print("armstrong number ")
else :
    print("not an armstrong number ")
