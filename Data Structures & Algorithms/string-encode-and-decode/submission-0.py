class Solution:

    def encode(self, strs: List[str]) -> str:
        ans1 = ""

        for x in strs:
            ans1 += str(len(x)) + "#" + x

        return ans1

    def decode(self, s: str) -> List[str]:
        ans2 = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1

            length = int(s[i:j])

            start = j + 1
            end = start + length

            ans2.append(s[start:end])

            i = end

        return ans2