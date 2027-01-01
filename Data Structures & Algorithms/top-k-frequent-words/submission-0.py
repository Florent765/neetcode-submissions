class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freqs = Counter(words)
        minHeap = [(-freq, word) for word, freq in freqs.items()]
        heapq.heapify(minHeap)

        res = []
        while k > 0:
            res.append(heapq.heappop(minHeap)[1])
            k -= 1
        
        return res