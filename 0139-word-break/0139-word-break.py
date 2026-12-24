class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(n):
            if dp[i]:
                for word in word_set:
                    if s[i:i+len(word)] == word:
                        dp[i+len(word)] = True

        return dp[n]