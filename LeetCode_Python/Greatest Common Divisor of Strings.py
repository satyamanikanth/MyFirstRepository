class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        
        gcd1=[]
		gcd2=[]
        
        for i in range(1,len(str1)+1):
            if(str1==str1[0:i]*int(len(str1)/i)):
                gcd1.append(str1[0:i])
               
            if(gcd1==""):
                gcd1.append(str1)

        for j in range(1,len(str2)+1):
            if(str2==str2[0:j]*int(len(str2)/j)):
                gcd2.append(str2[0:j])
                
            if(gcd2==""):
                gcd2.append(str2)
    
        lena=len(gcd1)
        lenb=len(gcd2)
        counter= min(len(gcd1),len(gcd2))

        GCD=""
        if(lena<lenb):
            for i in range(0,counter):
                if(gcd1[i] in gcd2):
                    GCD=gcd1[i]
        else:
            for j in range(0,counter):
                if(gcd2[j] in gcd1):
                    GCD=gcd2[j]   

        return GCD
		
###
# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
str1=input("Enter String1 : ")
str2=input("Enter String2 : ")
gcd1=[]
gcd2=[]
for i in range(1,len(str1)+1):
    if(str1==str1[0:i]*int(len(str1)/i)):
        gcd1.append(str1[0:i])
    if(gcd1==""):
        gcd1.append(str1)
print(gcd1)
for j in range(1,len(str2)+1):
    if(str2==str2[0:j]*int(len(str2)/j)):
        gcd2.append(str2[0:j])
    if(gcd2==""):
        gcd2.append(str2)
print(gcd2)
    
lena=len(gcd1)
lenb=len(gcd2)
counter= min(len(gcd1),len(gcd2))

GCD=""
if(lena<lenb):
    for i in range(0,counter):
        if(gcd1[i] in gcd2):
            GCD=gcd1[i]
else:
    for j in range(0,counter):
        if(gcd2[j] in gcd1):
            GCD=gcd2[j]    
            
    print("gcd for 2 strings is: "+GCD)

print("completed")
###