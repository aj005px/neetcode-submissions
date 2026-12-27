class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()

        j = 1

        for i in range(len(nums)):
            if nums[i] <= 0:
                continue

            if nums[i] < j:
                continue

            if nums[i] == j:
                j += 1
            else:
                return j

        return j