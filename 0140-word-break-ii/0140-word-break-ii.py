class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        memo = {}

        def dfs(i):
            if i == len(s):
                return [""]
            if i in memo:
                return memo[i]

            result = []
            for j in range(i + 1, len(s) + 1):
                word = s[i:j]
                if word in words:
                    for rest in dfs(j):
                        if rest:
                            result.append(word + " " + rest)
                        else:
                            result.append(word)

            memo[i] = result
            return result

        return dfs(0)