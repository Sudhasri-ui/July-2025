'''n = int(input("Enter a number: "))   # User enters 7
factorcount = 0

for i in range(1, n + 1):           # i goes from 1 to 7  and  n+1 means take upto 7 only 8 not included

    if n % i == 0:                  # check if i is a factor
        factorcount += 1           # count how many factors

if factorcount == 2:
    print("prime")
else:
    print("not a prime")
     '''

# divide by 10 logic
'''n=int(input())
c=0
while(n!=0):
    n=n//10
    c=c+1
print(c)
'''

# it will find the count of primes in given numbers for eg:1234   output: 4
def checkprimeornot(nums):
    count = 0
    for i in range(1, nums + 1):
        if nums % i == 0:
            count += 1
    return count == 2

n = int(input("Enter a number: "))
total = 0  # to store sum of prime digits

while n != 0:
    rem = n % 10
    if checkprimeornot(rem):
        total += rem
    n = n // 10

print("Sum of prime digits:", total)

