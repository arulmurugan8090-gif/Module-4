# Dictionary Operations in Python: Merging Two Dictionaries
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}


def merge(d1, d2):
    return {**d1, **d2}


merged_dict = merge(dict1, dict2)
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged Dictionary:", merged_dict)
