class Solution(object):
    def runningSum(self, nums):
       result = []
       sum=0
       for i in nums:
           sum=sum+i
           result.append(sum)
       return result