#bitmanipulations

#integer to binary
'''n=int(input())
binaryResult=""
while(n!=0):
    rem=n%2
    binaryResult+=str(rem) #string can be concatinated
    n=n//2
print(binaryResult[::-1])  #reverse


#other method
#n=13
#print(bin(n)[2::])'''

#binary to integer
'''binaryString="1111"
p2=1
result=0
for i in binaryString[::-1]:  #i=1
    if(i=='1'):
        result=result+p2
    p2=p2*2    #i=0
print(result)'''



'''bitwise operators
and,or,xor-even 0,max odd 1
leftshift- n*2^k
n=00001101  k=1
00011010

rightshift-  n/2^k
00000110

setbit-1
nonsetbit-0
n&(1<<k) formula (eg:1<<2 : 0100)'''

#check Kth bit(geekforgreeks)
'''class Solution:
    def checkKthBit(self,n,k):
        if((n&(1<<k)==0)):       #n=13,k=2   1101 & 0100(1<<2)==0100
            return False
        return True
n=int(input("n"))
k=int(input("k"))
sol = Solution()
result=sol.checkKthBit(n,k)
print(result)
'''

#convert non set bit(0) into set bit(1)
'''
def setKthBit(self,n,k):      #n=13,k=2   1101 | 0100(1<<2)==1101
    n=n|(1<<k)
    return n'''

#clear ith bit
'''n=int(input())
k=int(input())
n=n&(~(1<<k))       #n=13,k=2   1101 & 1011(1<<2)==1001(9)
print(n)'''

#toggle kth bit
'''n=int(input())
k=int(input())
n=n^(1<<k)       #n=13,k=2   1101 ^ 0100(1<<2)==1001(9)
print(n)'''

#remove right most set bit or last set bit
'''n=16   101000  (rightmost set bit1)
n-1=15    100111
    &     100000
formula : n&(n-1)
code:
n=int(input())
n=n&(n-1)
print(n)

If n is a power of 2:

Only one bit is set: e.g., 
        n = 8 →   1000

        n-1 = 7 → 0111
---------------------------
So, 1000 & 0111 = 0000
---------------------------
✅ So:
(n & (n - 1)) == 0 ➝ means n is a power of 2'''


'''
i = 0: check 0th bit of 101 → it's 1 → include nums[0] = a

i = 1: check 1st bit of 101 → it's 0 → don’t include nums[1]

i = 2: check 2nd bit of 101 → it's 1 → include nums[2] = c

✅ Subset: [a, c]'''
