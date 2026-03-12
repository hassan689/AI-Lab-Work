""" Write a function that reverses a string. The input string is given as
 an array of characters. You can use Python list to create the array of characters. 
Do not allocate extra space for another array, you must do this reversal by modifying 
the input array in- place with O(1) extra memory. """
#this is the task 1 
def reverse_the_string(string_data):
    left = 0 
    right = len(string_data) -1
    while left < right : 
        string_data[left] , string_data[right] = string_data[right] , string_data[left]
        right-=1
        left+=1
    print(string_data)
string_data = ["h","e","l","l","o"]
reverse_the_string(string_data)