
class Solution:
    def findLonelyPixel(self, picture: List[List[str]]) -> int:
        positions = {
            (i, row.index('B'))
            for i, row in enumerate(picture)
            if row.count('B') == 1
        }

        return sum(
            (col.index('B'), j) in positions
            for j, col in enumerate(zip(*picture))
            if col.count('B') == 1
        )
