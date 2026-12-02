class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        dic = {}

        for i in range(len(names)):
            dic[heights[i]] = names[i]

        sort = sorted(dic, reverse=True)

        return [dic[h] for h in sort]
