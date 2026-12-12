class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s=0
        l=[i for i in accumulate(nums)]
        return l


        