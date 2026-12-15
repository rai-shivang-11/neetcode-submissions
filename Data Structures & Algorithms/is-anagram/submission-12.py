class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashA = [0] * 26
        hashB = [0] * 26
        for i in s: 
            hashA[ord(i)-ord('a')] += 1
        for j in t: 
            hashB[ord(j)-ord('a')] += 1
        return True if hashA == hashB else False
        