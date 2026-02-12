s = set() 
s.add(20) 
s.add(20.0) 
s.add('20') 

print(s.__len__())

"""
20 (int) and 20.0 (float) are considered equal in Python because 20 == 20.0 evaluates to True.

Sets only keep unique values, so adding both 20 and 20.0 results in just one entry.

'20' (string) is different from both the integer and float, so it is stored separately.

Therefore, the set contains two unique elements: 20 (which represents both the integer and float) and '20' (the string).

"""