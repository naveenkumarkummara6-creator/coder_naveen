from math import gcd
class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        count = 0
        n = len(nums)
        for i in range(n):
            g = 0
            for j in range(i, n):
                g = gcd(g, nums[j])
                if g == k:
                    count += 1
                if g < k or g % k != 0:
                    break
        return count