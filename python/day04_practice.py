"""

Day 4 Practice: Fridge Class
Difficulty: Easy

Design a class Fridge that stores temperature readings for one fridge
and reports how often it fails the safety check.

Implement the Fridge class:

- Fridge(fridge_id) Creates a fridge with the given id and an empty list of readings.
- add_reading(temp) Adds the temperature temp (a float) to this fridge's readings.
- failure_rate() Returns the percentage of readings strictly above 5.0, as a float.
  If the fridge has no readings, return 0.0.

Example 1:
Input:
  f = Fridge("F1")
  f.add_reading(3.2)
  f.add_reading(6.1)
  f.add_reading(4.0)
  f.add_reading(7.5)
  f.fridge_id
  f.readings
  f.failure_rate()
Output:
  "F1"
  [3.2, 6.1, 4.0, 7.5]
  50.0
Explanation: 2 of the 4 readings (6.1 and 7.5) are above 5.0, so 2 / 4 * 100 = 50.0.

Example 2:
Input:
  f = Fridge("F2")
  f.failure_rate()
Output:
  0.0
Explanation: No readings yet, so return 0.0 instead of dividing by zero.

Example 3:
Input:
  f = Fridge("F3")
  f.add_reading(5.0)
  f.add_reading(2.0)
  f.failure_rate()
Output:
  0.0
Explanation: 5.0 is not strictly above 5.0, so it passes.

Constraints:
- fridge_id is a non-empty string.
- -30.0 <= temp <= 30.0
- At most 1000 calls to add_reading.

Follow-up:
Using your read_readings() generator from Day 3, load readings.txt into a
dict that maps fridge_id -> Fridge object, then print each fridge's failure rate.

"""

from day03_practice import read_readings


class Fridge:
    def __init__(self, fridge_id):
        self.fridge_id = fridge_id
        self.readings = []

    def add_reading(self, temp):
        self.readings.append(temp)

    def failure_rate(self):
        if not self.readings:
            return 0.0

        fails = sum(1 for t in self.readings if t > 5)
        return fails / len(self.readings) * 100


if __name__ == "__main__":
    f = Fridge("F1")
    f.add_reading(3.2)
    f.add_reading(6.1)
    f.add_reading(4.0)
    f.add_reading(7.5)

    print(f.fridge_id)
    print(f.readings)
    print(f.failure_rate())

    fridges = {}

    for fridge_id, temp in read_readings("./readings.txt"):
        if fridge_id not in fridges:
            fridges[fridge_id] = Fridge(fridge_id)
        fridges[fridge_id].add_reading(temp)

    for fridge_id, fridge in fridges.items():
        print(f"{fridge_id}: {fridge.failure_rate():.1f}%")
