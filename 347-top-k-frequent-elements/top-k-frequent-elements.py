class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        count = {}
        maxi = 0

        for n in nums:
            count[n] = 1 + count.get(n, 0)
            if count[n] > maxi:
                maxi = count[n]
        
        numbers_count = [set() for _ in range(maxi + 1)]

        for n, cnt in count.items():
            numbers_count[cnt].add(n)
        
        res = []

        for i in range(maxi, -1, -1):
            
            for n in numbers_count[i]:
                res.append(n)
            
            if len(res) == k:
                return res

        return res
