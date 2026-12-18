class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums:
            return 0
        
        front = 0
        back = len(nums) - 1

        while front != back:
            if nums[front] == val: # cur val is val
                nums[front], nums[back] = nums[back], nums[front]
                back -= 1
            else:
                front += 1
        return front + (1 if nums[front] != val else 0)
