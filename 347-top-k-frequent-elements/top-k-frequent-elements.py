class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        elements = []
        for num, cnt in count.items():
            elements.append((num, cnt))
        
        elements.sort(key = lambda x: x[1], reverse = True)

        res = []

        for i in range(k):
            res.append(elements[i][0])

        return res
