class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x=len(nums)
        dup =[]
        for i in nums:
            if i not in dup:
                dup.append(i)
        if len(dup)==x:
            return False
        else:
            return True