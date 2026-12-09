

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ohh = defaultdict(int)

        for num in nums:
            ohh[num] += 1

        cool = sorted(ohh.items(), key=lambda x: x[1], reverse=True)

        result = []
        for i in range(k):
            result.append(cool[i][0])

        return result