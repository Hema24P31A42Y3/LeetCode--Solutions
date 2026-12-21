class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        list=[]
        total=0
        for i in nums:
            total=total+i
            list.append(total)
        return list