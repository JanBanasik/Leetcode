from math import lcm
from dataclasses import dataclass



class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        left = 1
        right = n * min(a, b, c)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(a, b, c)
        
        while left < right:
            mid = (left + right) // 2

            numbers = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // ac - mid // bc
                + mid // abc
            )
            if numbers >= n:
                right = mid
            else:
                left = mid + 1
        
        return left