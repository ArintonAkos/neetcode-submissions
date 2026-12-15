from collections import defaultdict

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        max_len = 0

        seen = {}

        for right, c in enumerate(s):
            c = s[right]
            
            if c in seen and seen[c] >= left:
                left = seen[c] + 1

            seen[c] = right
            max_len = max(max_len, right - left + 1)

        return max_len