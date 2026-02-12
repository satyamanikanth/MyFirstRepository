class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        if(len(word1)<len(word2)):
            a=len(word1)
            c=word2[len(word1):len(word2)]
        else:
            a=len(word2)
            c=word1[len(word2):len(word1)]
        b=[]
        for i in range(0,a):
            b.append(word1[i])
            b.append(word2[i])
    
        b.append(c)
        return "".join(b)

