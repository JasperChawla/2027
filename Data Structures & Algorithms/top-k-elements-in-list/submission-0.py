class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}

        for n in nums:
            if n not in result:
                result[n] = 1
            else:
                result[n] += 1

        pairs = sorted(result.items(), key=lambda x: x[1], reverse=True)

        answer = []

        for i in range(k):
            answer.append(pairs[i][0])

        return answer