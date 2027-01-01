class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for y in range(len(nums)):
            for z in range(len(nums)):
                if nums[y] + nums[z] == target and  y != z:
                    return [y, z]




