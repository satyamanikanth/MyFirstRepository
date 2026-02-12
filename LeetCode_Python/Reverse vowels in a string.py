class Solution:
    def reverseVowels(self, s: str) -> str:
        str1=list(s)
        vowels=['a','e','i','o','u','A','E','I','O','U']
        ind=[]
        for i in range(0,len(str1)):
            if(str1[i] in vowels):
                ind.append(i)
        j=0
        strlen=len(ind)

        while j<int(strlen/2):
            k=ind[j]
            l=ind[strlen-1-j]
            a=str1[k]
            str1[k]=str1[l]
            str1[l]=a
            j+=1
        str2="".join(str1)
        return(str2)
        