#is_safe(temp) returns True if temp is 5 or less, otherwise False

def is_safe(temp, limit=5):
    """
    Returns Boolean value True if temperature is equal to or less than limit, otherwise False.

    params:
    temp -- float temperature value
    limit -- float limit value (default is 5)

    returns:
    Boolean value True if temp is equal to or less than limit, otherwise False.
    """
    
    return temp <= limit

print(is_safe(34))
print(is_safe(4, -18))
print(is_safe(5)) #Edge case


#average(nums) returns the average of a list

sample_numbers = [7,3,4,2,45,4565,123452345,12343454541234,1234,134124324,12321434,214234]

def average(nums):
    """
    Gives the average of numbers given in a list.

    params:
    nums -- list of float values

    returns: 
    float value average of the given numbers in the list.
    """

    if not nums:
        return 0.0
    return sum(nums) / len(nums)

print(average(sample_numbers))
print(average([])) #edge case


#count_fails(temps) returns how many temperatures are above 5

temperature_list = [34,12,4,3,123,4,5,4,565,65,34,234,54,565,3]
edge_case_list_1 = [5]


def count_fails(temps, limit=5):
    """Return how many temperatures are above the safe limit."""

    return sum( not is_safe(t, limit) for t in temps)

print(count_fails(temperature_list))
print(count_fails(edge_case_list_1))


#c_to_f(c) returns Fahrenheit, using c * 9/5 + 32

def c_to_f(c):
    """Convert Celsius to Fahrenheit."""

    return c*9/5+32

print(c_to_f(0)) 
print(c_to_f(100))    
print(c_to_f(-40))

#summary(temps) returns a tuple: (lowest, highest, average). Use your average function inside it.

def summary(temps):
    """Return a tuple of (lowest, highest, average) temperatures."""

    if not temps:
        return (None, None, None)
    return (min(temps), max(temps), average(temps))

print(summary(temperature_list))
print(summary([])) #edge case


#sort this list by temperature, hottest first, using sorted() with a lambda:

readings = [("F1", 3.2), ("F2", 7.5), ("F3", 4.1), ("F4", 6.0)]

def sort_fn(readings):

    """Sort a list of tuples by the second element (temperature) in descending order."""

    return sorted(readings, key= lambda x: x[1], reverse=True)

print(sort_fn(readings))
print(sort_fn([])) #edge case