class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        result = {}

        for char in s:
            if char not in result:
                result[char] = 1
            else:
                result[char] += 1

        for char in t:
            if char not in result:
                return False

            result[char] -= 1

            if result[char] < 0:
                return False

        return True