class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            count = 26* [0]
            for c in s:
                count[ord(c) - ord('a')] +=1
            key = tuple(count)
            
            if key not in map:
                map[key] = []
            map[key].append(s)
        return list(map.values())


        