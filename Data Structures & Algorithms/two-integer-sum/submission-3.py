class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenMap = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seenMap:
                 return [seenMap[complement], i]
            seenMap[nums[i]] = i
        return []
