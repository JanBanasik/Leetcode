class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        n: int = len(arr)

        res = [-1] * n
        max_so_far = arr[-1]

        for i in range(n - 2, -1, -1):
            res[i] = max_so_far
            max_so_far = max(max_so_far, arr[i])
        return res