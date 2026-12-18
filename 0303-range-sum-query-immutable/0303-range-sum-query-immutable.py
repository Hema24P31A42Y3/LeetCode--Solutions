class NumArray(object):

    def __init__(self, nums):
        self.prefix = []
        total = 0

        for i in nums:
            total = total + i
            self.prefix.append(total)

    def sumRange(self, left, right):
        if left == 0:
            return self.prefix[right]

        return self.prefix[right] - self.prefix[left - 1]


obj = NumArray([-2, 0, 3, -5, 2, -1])

print(obj.sumRange(0, 2))
print(obj.sumRange(2, 5))
print(obj.sumRange(0, 5))