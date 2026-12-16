class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ntoi = defaultdict(list)
        for i, num in enumerate(nums):
            ntoi[num].append(i)
        for n in nums:
            rem = target - n
            if rem in ntoi:
                if rem == n:
                    if len(ntoi[n]) > 1: return ntoi[n]
                else:
                    return [ntoi[n][0], ntoi[rem][0]]

        