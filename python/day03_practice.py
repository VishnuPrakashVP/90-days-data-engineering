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


if __name__ == "__main__":
    gen = read_readings("readings.txt")
    print(gen)
    print(next(gen))
    print(next(gen))

    for fridge, temp in read_readings("readings.txt"):
        print(fridge, temp)

    print(sum_to_million(1_000_001))
    print(add(2, 3))
