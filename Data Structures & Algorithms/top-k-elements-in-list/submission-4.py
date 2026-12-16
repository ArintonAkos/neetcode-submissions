import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        top_k = []

        for num, count in counts.items():
            if len(top_k) >= k:
                if count > top_k[0][0]:
                    heapq.heappop(top_k)
                    heapq.heappush(top_k, (count, num))
            else:
                heapq.heappush(top_k, (count, num))
                
        res = []
        for i in range(k):
            res.append(heapq.heappop(top_k)[1])

        return res