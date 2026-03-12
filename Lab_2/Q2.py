"""
Given a sorted list of integers, create a function to perform binary search on the list
and return the index of the target element. If the target element is not found, return -1.
Example 1:
arr = [1, 3, 5, 7, 9, 11]
target = 7
Example 2: 
arr = [2, 4, 6, 8, 10, 12, 14]
target = 5
"""
#so basically we have to do the binary search here
def binary_search(target , values):
    high = (len(values) - 1) 
    low  = 0 
    while low <=high :
        mid = int((low + high)/ 2)
        if  values[mid] == target :
            return 1 
        if values[mid] < target :
            low = mid + 1 
        elif values[mid] >  target :
            high = mid - 1 
    return 0 
no_data = []
while 1 :
    try:
         input_number = int(input("Enter array no : " ))
         if input_number== -1 :
             break 
         else : 
            no_data.append(input_number)
    except Exception as e:
         print("Enter the valid number" + e )
target = int(input("Enter the Target : "))
print(f"{target} is found in {no_data}" if binary_search(target, no_data) == 1 else "sorry nothing is found in the array")
