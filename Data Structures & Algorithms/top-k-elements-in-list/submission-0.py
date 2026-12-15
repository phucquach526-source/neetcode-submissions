class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [ [] for i in range(len(nums) +1)]

        for c in nums:
            count[c] = count.get(c, 0) +1
        for c, n in count.items():
            freq[n].append(c)
        
        res = []
        for i in range (len(freq)-1, 0, -1 ):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res




            
        