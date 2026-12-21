class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        cur = nums[0]

        for num in nums:
            count += 1 if cur == num else -1
            if count < 0:
                count = 0
                cur = num
        
        return cur