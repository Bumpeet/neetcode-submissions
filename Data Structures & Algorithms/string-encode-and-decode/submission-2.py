class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ''
        for word in strs:
            ans += str(len(word))+'#'+word
        return ans

    def decode(self, s: str) -> List[str]:
        i = 0
        ans = []
        while i < len(s):
            curr = s[i]
            hop = ''
            while curr!='#':
                hop += curr
                i+=1
                curr = s[i]
            hop = int(hop)
            ans.append(s[i+1:i+1+hop])
        
            i = i+1+hop

        return ans
