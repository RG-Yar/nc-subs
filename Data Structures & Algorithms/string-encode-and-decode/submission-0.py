class Solution:

    def encode(self, strs: List[str]) -> str:
        newstr= ""
        for word in strs:
            newstr = newstr + str(len(word)) + "#" + word
        return newstr


    def decode(self, s: str) -> List[str]:
        lst = []
        i = 0
        while i< len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            wordlen = s[i:j]
            start = j + 1
            end = start + int(wordlen)
            lst.append(s[start:end])
            i = end
        
        return lst




