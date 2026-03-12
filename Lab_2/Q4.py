""" Given a list of tuples, extract all unique elements into a single tuple.
Input: [(1,2), (2,3), (3,4)]
Output: (1,2,3,4) """
tup = [(1,2), (2,3), (3,4)] 
main_tuple = tuple(dict.fromkeys(x for pair in tup for x in pair))
print(main_tuple)
