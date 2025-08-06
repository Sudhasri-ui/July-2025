#power of two(leetcode)
'''class Solution:
    def isPowerOfTwo(self,n):
        if(n==0):            #if n itself 0 False
            return False
        return n&(n-1)==0    #n=8(1000)  n-1=7(0111)  n&(n-1):True(0000)'''

#subsets(leetcode78)
'''
class Solution:
    def subsets(self,nums):
        n=len(nums)  #3
        total_subsets=1<<n  #1<<3
        ans=[]
        for val in range(total_subsets):  #val=5 in case of n=3 val is from 0 to 7
            lst=[]
            for i in range(n):
                if(val &(1<<i)):     #101(5)&100(1<<2):100  then 0 and 2 index will append in list
                    lst.append(nums[i])
            ans.append(lst)
        return ans
nums=list(map(int,input().split()))
sol = Solution()
result=sol.subsets(nums)
print(result)

'''

#check subsequence in array
#ip- arr=[1,2,7,6,10] k=8    op-yes  explaination:[2,6] [1,7] sum upto 8












