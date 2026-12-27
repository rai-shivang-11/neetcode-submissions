class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            h = [0]*26
            for i in s:
                h[ord(i)-ord('a')] += 1
            dic[tuple(h)].append(s)
        return list(dic.values())