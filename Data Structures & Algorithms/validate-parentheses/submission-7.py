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
            if c in pair:
                if not seen or seen.pop() != pair[c]:
                    return False
            else:
                seen.append(c)
            

        return not seen