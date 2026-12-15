class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res = []
        ans = []
        temp = 0

        for i in words:
            if temp + len(i) + len(ans) <= maxWidth:
                ans.append(i)
                temp += len(i)

            else:
                spaces = maxWidth - temp

                if len(ans) == 1:
                    line = ans[0] + " " * spaces
                else:
                    gaps = len(ans) - 1
                    space_each = spaces // gaps
                    extra = spaces % gaps

                    line = ""
                    for j in range(gaps):
                        line += ans[j] + " " * (space_each + (1 if j < extra else 0))
                    line += ans[-1]

                res.append(line)
                ans = [i]
                temp = len(i)

        # Handle the last line (left justified)
        line = " ".join(ans)
        line += " " * (maxWidth - len(line))
        res.append(line)

        return res