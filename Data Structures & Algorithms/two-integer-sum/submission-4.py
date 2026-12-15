class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {num: index for (index, num) in enumerate(nums)}

        for (i, num) in enumerate(nums):
            to_find = target - num
            if to_find in seen and seen[to_find] != i:
                return [i, seen[to_find]]
                
