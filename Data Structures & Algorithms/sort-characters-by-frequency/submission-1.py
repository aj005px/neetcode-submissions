class Solution:
    def frequencySort(self, s: str) -> str:
        hashmap = {}

        for i in s:
            hashmap[i] = hashmap.get(i, 0) + 1

        res = ""
        seen = set()

        sorted_keys = sorted(hashmap, key=lambda x: hashmap[x], reverse=True)

        for i in sorted_keys:
            if i not in seen:
                res += i * hashmap[i]
                seen.add(i)

        return res