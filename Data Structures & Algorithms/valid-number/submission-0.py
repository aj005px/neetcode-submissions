class Solution:
    def isNumber(self, s: str) -> bool:
        digit = False
        dot = False
        exp = False

        for i in range(len(s)):
            if s[i].isdigit():
                digit = True

            elif s[i] in "+-":
                if i > 0 and s[i-1] not in "eE":
                    return False

            elif s[i] == ".":
                if dot or exp:
                    return False
                dot = True

            elif s[i] in "eE":
                if exp or not digit:
                    return False
                exp = True
                digit = False

            else:
                return False

        return digit