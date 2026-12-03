class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = defaultdict(int)
        res = []
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] += 1
        for n, i in count.items():
            freq[i].append(n)

        
        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]:
                res.append(num)
            if len(res) == k:
                return res