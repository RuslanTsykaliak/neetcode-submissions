class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        find_target = {}

        for i, n in enumerate(nums):
            diff = target - nums[i]
            if diff in find_target:
                return [find_target[diff], i]
            find_target[n] = i
        return []