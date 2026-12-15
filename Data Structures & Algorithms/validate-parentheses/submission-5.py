class Solution:
    def isValid(self, s: str) -> bool:
        opens  = '[({'
        pair = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        seen = []

        for c in s:
            if c in opens:
                seen.append(c)
            else:
                if len(seen) <= 0 or seen[-1] != pair[c]:
                    return False

                seen.pop()
            

        return len(seen) == 0