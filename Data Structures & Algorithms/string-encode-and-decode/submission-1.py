class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            l = len(s)
            if l<=9:
                l = '00'+str(l)
            elif l>9 and l<=99:
                l = '0'+str(l)
            res += str(l)+s
        # print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i=0
        while i<len(s):
            get_len = int(s[i:i+3])
            start=i+3
            end=start+get_len
            res.append(s[start:end])
            i=end
        
        return res

