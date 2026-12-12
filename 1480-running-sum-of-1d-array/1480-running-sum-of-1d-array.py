class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        '''s=0
        l=[i for i in accumulate(nums)]
        return l'''
        l=[0]*len(nums)
        l[0]=nums[0]
        for i in range(1,len(nums)):
            l[i]=nums[i]+l[i-1]
        return l


        