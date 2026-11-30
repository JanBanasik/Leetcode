class Solution:
    def findLonelyPixel(self, picture: List[List[str]]) -> int:
        rows = [row.count('B') for row in picture]
        cols = [col.count('B') for col in zip(*picture)]

        return sum(
            pixel == 'B' and rows[i] == cols[j] == 1
            for i, row in enumerate(picture)
            for j, pixel in enumerate(row)
        )