import math

#Task 1: Write greet(name, city="Islamabad") that returns Hello Ali from Islamabad! . 
# Call it once with the default city and once with a different city.
def greet(name , city="Islamabad"):
    return f"Hello {name} from {city}."
print(greet("Ali"))
print(greet("Ali","Attock"))

# Task 2: Write rectangle_area(length, width) and circle_area(radius) that return the area. 
# Round the circle area to 2 decimal places
def rectangle_area(length,width):
    return length*width

def circle_area(radius):
    area = round(math.pi*(radius**2), 2)
    return area

print(rectangle_area(12,17))
print(circle_area(7))

# Task 3: Prime Checker
def is_prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True
print(is_prime(8))
# printing prime numbers btw 1 to 50
for i in range(1,50):
    if is_prime(i) == True:
        print(i)

# Task 4:Write get_stats(numbers) that returns the minimum,maximum and average of a list as three values.
# Call it and unpack the result.

def get_stats(numbers):
    highest = max(numbers)
    lowest = min(numbers)
    average = sum(numbers)/len(numbers)
    return (highest,lowest,average)

highest,lowest,average = get_stats([10, 20, 30, 40])
print(f"highest: {highest}")
print(f"lowest: {lowest}")
print(f"average: {average}")

# Task 5: Temperature converter
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def convert(value, unit):
    unit = unit.strip().upper()
    if unit == "C":
        return celsius_to_fahrenheit(value)
    elif unit == "F":
        return fahrenheit_to_celsius(value)
    else:
        return "Invalid unit"

print(convert(100, "C"))   # 212.0
print(convert(212, "F"))   # 100.0

# Task 6: String utility
def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count

def reverse_words(sentence):
    words = sentence.split()
    reversed_list = []

    for i in range(len(words) - 1, -1, -1):
        reversed_list.append(words[i])

    return " ".join(reversed_list)

print(count_vowels("Education"))        # 5
print(reverse_words("I love Python"))   # Python love I

# Task 7:Grade report
def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"
    elif marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"

def report(students):
    passed = 0

    for name, marks in students.items():
        grade = calculate_grade(marks)
        print(f"{name}: {marks}, Grade: {grade}")

        if 50 <= marks <= 100:
            passed += 1

    print(f"Students passed: {passed}")

report({"Ali": 85, "Sara": 92, "Usman": 45, "Ayesha": 50})