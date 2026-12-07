from functools import wraps
import time


# Generator to read readings and covert them into tuple after converting temperature into a float
def read_readings(path):
    """Yield (fridge, temp) tuples from a 'fridge,temp' file, one line at a time."""
    with open(path) as f:
        for line in f:
            fridge, temp = line.strip().split(",")
            yield (fridge, float(temp))


# Decorator
def timer(func):
    """Print how long the decorated function takes to run; return its result unchanged."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        elapsed = end_time - start_time
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper


@timer
def sum_to_million(number_range):
    return sum(range(number_range))


@timer
def add(a, b):
    return a + b


#Bonus Programs

#Given a string text of words separated by single spaces, return a dictionary that maps each word to the number of times it appears.
#My Answer
def word_count(word):
    word_count_dict = {}
    for text in word.split():
        if text not in word_count_dict:
            word_count_dict[text] = 1
        else:
            word_count_dict[text] += 1
    return word_count_dict

#shorter version using get
def word_count_alt(word):
    count = {}
    for text in word.split():
        count[text] = count.get(text ,0) + 1
    return count

#Given a string s, return True if it's a palindrome, otherwise False.
def is_palindrome(phrase):
    stripped_phrase = phrase.replace(" ","").lower()
    return stripped_phrase == stripped_phrase[::-1]

#Given a list items, return a new list with duplicates removed, keeping the first occurrence of each item in its original order.
#my answer
def remove_duplicates(items):
    seen ={}
    output = []
    for item in items:
        if seen.get(item) == None:
            output.append(item)
            seen[item] = 1
        else:
            seen[item] = seen[item] + 1

    return output

#Better answer using set
def remove_duplicates_alt(items):
    # Time O(n): checking 'in' a set is O(1)
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


#Given a non-empty list of integers nums, return the largest value without using max(), sorted() or .sort()
def my_max(nums):
    if len(nums) != 0:
        maximum = nums[0]
        for num in nums[1:]:
            if num > maximum:
                maximum = num
        return maximum
    else:
        raise ValueError("my_max() arg is an empty list")





if __name__ == "__main__":
    gen = read_readings("readings.txt")
    print(gen)
    print(next(gen))
    print(next(gen))

    for fridge, temp in read_readings("readings.txt"):
        print(fridge, temp)

    print(sum_to_million(1_000_001))
    print(add(2, 3))


    print(word_count("tea tea chai"))
    print(word_count_alt("tea tea chai"))

    print(is_palindrome("Masala Chai"))
    print(is_palindrome("Never odd or even"))

    print(remove_duplicates(["tea", "chai", "chai", "coffee", "tea"]))
    print(remove_duplicates_alt(["tea", "chai", "chai", "coffee", "tea"]))

    print(my_max([1, 2, 3, 4, 5]))