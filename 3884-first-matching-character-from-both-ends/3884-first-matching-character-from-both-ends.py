class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n: int = len(s)
        for i in range(n // 2 + 1):
            if s[i] == s[n - i - 1]:
                return i
        return -1
