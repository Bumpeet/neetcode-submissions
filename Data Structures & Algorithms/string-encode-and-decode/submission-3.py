class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded_string = ""

        for string in strs:
            len_str = len(string)
            # print(string)
            if len_str<10:
                len_str = "00"+str(len_str)
            elif len_str<100:
                len_str = "0"+str(len_str)
            else:
                len_str = str(len_str)
            
            encoded_string = encoded_string + len_str + string 
            # print("encodes", encoded_string)

        return encoded_string


    def decode(self, s: str) -> List[str]:
        itr = 0
        strs = []
        # print("lens", s)
        # x = ["hello"]
        # x.append("")
        # print(x)

        while itr < len(s):
            # print(itr)
            len_string = int(s[itr:itr+3])
            start = itr+3
            end = start+len_string
            # print("end", end)
            strs.append(s[start:end])
            itr = end
           

        
        return strs


