# Problem: Find Element in Array
# Platform: HackerRank
# Concepts: Arrays, Loops
# Difficulty: Easy

"""
Check whether the given element exists in the array.
Print 'Yes' if found, otherwise print 'No'.
"""

# Solution 
def is_leap(year):
    if year % 4 == 0 :
        return"True"
    elif year % 100 == 0 :
        return"False"
    elif year % 400 == 0 :
        return"True"
    else:
        return "False"
     

year = int(input())
print(is_leap(year))