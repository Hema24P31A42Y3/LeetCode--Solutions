class Solution:
    def numDecodings(self, s):
        n = len(s)
        # dp[i] = i nunchi chivari varaku enni ways
        dp = [0] * (n + 1)
        dp[n] = 1  # empty string ki 1 way
        
        for i in range(n - 1, -1, -1):
            if s[i] == "0":
                dp[i] = 0
                continue
            
            # 1 digit theesuko
            dp[i] = dp[i + 1]
            
            # 2 digits theesuko, 10 to 26 madhyalo unte
            if i + 1 < n and int(s[i:i+2]) <= 26:
                dp[i] += dp[i + 2]
        
        return dp[0]