class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def Counter(anagram):
            counter = [0]*27
            for achar in anagram:
                counter[ord(achar)-97] += 1
            
            return str(counter)

        anagram_dict = {}
        for anagram in strs:
            key_anagram = Counter(anagram)
            
            if key_anagram in anagram_dict:
                anagram_dict[key_anagram].append(anagram)
            else:
                anagram_dict[key_anagram]=[anagram]
        
        return list(anagram_dict.values())

         