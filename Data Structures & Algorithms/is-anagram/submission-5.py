class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        hash_s, hash_t = {}, {}
        for c in s:
            hash_s[c] = hash_s.get(c,0) +1
        
        for c in t:
            hash_t[c] = hash_t.get(c,0)+1
        
        for k in hash_s:
            if hash_s[k] != hash_t.get(k,0):
                return False
        return True

