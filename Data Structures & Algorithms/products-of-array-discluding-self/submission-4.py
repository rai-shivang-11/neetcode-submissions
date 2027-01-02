class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro = 1
        c = 0
        for n in nums:
            if n == 0:
                if c > 1: 
                    pro = 0
                    break
                else:
                    c+=1
            else:
                pro = pro *n

        out = [0]*len(nums)
        if not c:
            for i,n in enumerate(nums):
                out[i] = pro//nums[i]
            
        elif c == 1:
            for i,n in enumerate(nums):
                if n == 0:
                    out[i] = pro
        return out
