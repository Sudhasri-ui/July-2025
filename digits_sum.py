
#if input==14 then output sld be 5
def sum_digits(n):
    while n>=10:
        digits_sum=0
        while n>0:
            digits_sum+=n%10
            n=n//10
        n=digits_sum
    return n
num=int(input())
result=sum_digits(num)
print("final",result)
