import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        top_k = []

        for num, count in counts.items():
            heapq.heappush(top_k, (count, num))
            
            if len(top_k) > k:
                    heapq.heappop(top_k)

        return [num for _, num in top_k]