class Solution:
    def lengthOfLastWord(self, s):
        i = len(s) - 1
        length = 0
        
        # 1. Skip spaces at end
        while i >= 0 and s[i] == ' ':
            i -= 1
        
        # 2. Count last word
        while i >= 0 and s[i] != ' ':
            length += 1
            i -= 1
        
        return length