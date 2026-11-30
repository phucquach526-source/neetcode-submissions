class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_Set = set()
        for n in nums:
            if n in hash_Set:
                return True
            hash_Set.add(n)
        return False