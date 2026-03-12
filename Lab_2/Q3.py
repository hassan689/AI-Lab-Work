"""     
3. Most common values in a dictionary
Given a dictionary, return the key(s) of the value(s) that appear most often. If there is a tie, return all keys.
Example 1:
data = {"x": 7, "y": 8, "z": 7, "w": 8}
output: ["x", "z", "y", "w"]
Example  2: 
data = {"a": 4, "b": 2, "c": 4, "d": 6, "e": 6, "f": 6}
output: ["d", "e", "f"]
"""
def most_common_values(data):
    freq = {}
    for val in data.values():
        freq[val] = freq.get(val, 0) + 1
    max_freq = max(freq.values())
    result = [k for k, v in data.items() if freq[v] == max_freq]
    return result
data1 = {"x": 7, "y": 8, "z": 7, "w": 8}
print(most_common_values(data1))   
data2 = {"a": 4, "b": 2, "c": 4, "d": 6, "e": 6, "f": 6}
print(most_common_values(data2)) 