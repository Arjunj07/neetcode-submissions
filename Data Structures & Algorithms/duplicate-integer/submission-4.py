class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        newNums = set(nums)
        print(newNums)
        return len(nums) != len(newNums)
