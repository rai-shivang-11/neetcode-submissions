class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs: return "EMPTYYYYYY"
        out = ""
        for s in strs:
            s+= "/n/"
            out+= s
        out = out[:-3] 
        return out

    def decode(self, s: str) -> List[str]:
        if s == "EMPTYYYYYY": return []
        out = s.split("/n/")
        return out