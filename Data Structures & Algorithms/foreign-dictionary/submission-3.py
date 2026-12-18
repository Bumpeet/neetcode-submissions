class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        self.dicti = {}
        for word in words:
            for c in word:
                self.dicti[c] = set()

        for i in range(len(words)-1):
            ans = self.order(words[i], words[i+1])
            if ans is True:
                continue
            elif ans:
                self.dicti[ans[0]].add(ans[1])
            else:
                return ""
        
        def dfs(letter):
            if letter in cache:
                return cache[letter]

            cache[letter] = True

            for c in self.dicti[letter]:
                if dfs(c):
                    return True
            
            cache[letter] = False
            res.append(letter)
            
        cache = {}
        res = []
        for key in self.dicti:
            if dfs(key):
                return ""

        res.reverse()
        return "".join(res)
        

    def order(self, before, after):
        i = 0
        while i<len(before) and i<len(after):
            if before[i]!=after[i]:
                return (before[i], after[i])
            i+=1
        if len(before)>len(after):
            return None
        return True

        