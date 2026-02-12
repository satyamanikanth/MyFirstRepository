a='satstyyab'
for i in range(0,len(a)):
    if a[i] in a[i+1:] or a[i] in a[:i]:
        continue
    else:
        print(a[i])
        break