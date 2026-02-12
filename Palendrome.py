"""
def flatten(lst):
    flat = []
    for item in lst:
        if isinstance(item, list):
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat

nested_list = [1, [2, [3, 4]], 5]
print(flatten(nested_list))
"""

a=[1,2,3]
b=[4]
b.extend(a)
print(b)