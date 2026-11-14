class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # O(1) time
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False