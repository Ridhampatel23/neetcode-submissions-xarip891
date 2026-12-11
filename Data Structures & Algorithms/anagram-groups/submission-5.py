class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for str in strs:
            char = [0] * 26
            for i in range(len(str)):
                char[ord(str[i]) - ord('a')] += 1
            res[tuple(char)].append(str)
        
        return list(res.values())
               

        