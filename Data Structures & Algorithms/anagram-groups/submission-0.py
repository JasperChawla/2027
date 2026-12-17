class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for char in strs:
            wrd = "".join(sorted(char))

            if wrd not in result:
                result[wrd] = [char]
            else:
                result[wrd].append(char)

        return list(result.values())