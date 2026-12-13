class Solution:
    def replaceDigits(self, s: str) -> str:
        result: str = ""

        for index, c in enumerate(s):
            if index % 2 == 0:
                result += c
            else:
                result += self.shift(s[index - 1], int(c))
        return result

    
    def shift(self, c, number):
        return chr(ord(c) + number)