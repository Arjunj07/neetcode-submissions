class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq={}
        for i ,num in enumerate(nums):
            need = target-num
            if need in freq:
                return [freq[need],i]
            freq[num]=i