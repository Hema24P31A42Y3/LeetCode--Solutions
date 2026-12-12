class Solution(object):
    def maximumWealth(self, accounts):
        count=0
        for row in accounts:
            total=sum(row)
            if total > count:
                count=total
        return count

        