class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        l=r=0
        for i in pushed:
            pushed[l] = i
            l+=1
            while l>0 and pushed[l-1] == popped[r]:
                r+=1
                l-=1
        return l == 0
