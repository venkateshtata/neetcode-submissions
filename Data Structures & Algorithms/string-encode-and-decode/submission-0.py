class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for word in strs:
            s += str(len(word)) + "#" + word
        
        return s



    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            start = j+1
            res.append(s[start:start+length])
            i = start + length
        return res
            

