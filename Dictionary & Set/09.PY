s = {8, 7, 12, "Harry", [1,2]} 
print(s)

'''
A set in Python can only contain hashable (immutable) objects. 
Lists are mutable and therefore not hashable, which means you cannot directly put a list inside a set:

 You cannot have a list inside a set at all, so the question of changing its values doesn’t arise.

 If you use a tuple instead of a list, it works because tuples are immutable and hashable:
'''