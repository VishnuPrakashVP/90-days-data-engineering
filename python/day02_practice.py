# Bonus: from day01_practice import average, then print the average temperature.
from day01_practice import average


fridges = [f"F{i}" for i in range(1, 21)]
temps = [3.2, 7.5, 4.1, 6.0, 2.8, 5.0, 8.3, 4.4, 1.9, 5.1, 3.3, 9.0, 4.0, 2.2, 6.6, 3.9, 4.8, 5.5, 0.5, 4.9]

# check(temp, limit=5) returns "PASS" or "FAIL" in one line.


def check(temp, limit=5):
    """
    Checks temperature is at or below the limit

    params:
    temp - float temperature value
    limit - default value is 5
    """
    return "PASS" if temp <= limit else "FAIL"


# results: a list comprehension that turns temps into PASS/FAIL values.

results = [check(temperature) for temperature in temps]


# report: a dict comprehension like {"F1": "PASS", "F2": "FAIL", ...}. Hint: zip(fridges, temps).

report = {fridge: check(temp) for fridge, temp in zip(fridges, temps)}


# failed: a list comprehension of just the fridge names that failed. Hint: put the if at the end.

failed = list(fridge for fridge, status in report.items() if status == "FAIL")


if __name__ == "__main__":
    print(check(40))
    print(check(5.0))
    print(check(5.1))
    print("Results: ", results)
    print("Report: ", report)
    print("Failed: ", failed)
    print("Average: ", average(temps))
