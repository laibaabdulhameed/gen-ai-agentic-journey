# Task 1:. Positive, negative or zero
num = int(input("Enter number: "))
if num < 0:
    print("Negative")
elif num > 0:
    print("Positive")
else:
    print("Zero")
    
# Task 2: Even or odd
num = int(input("Enter number: "))
if num%2==0:
    print("Even")
else:
    print("Odd")

# Task 3: login system
username = "admin"
pasword = "1234"
name = input("Name: ")
pswd = input("Pasword: ")
if name != username:
    print("User not found")
elif pswd != pasword:
    print("Wrong pasword")
else:
    print("Login")

# Task 4: Grade calculator
marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Fail")

# Task 5: Largest of three
a = int(input("First number: "))
b = int(input("Second number: "))
c = int(input("Third number: "))

if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c

print(f"Largest: {largest}")

# Task 6: Leap year
year = int(input("Year: "))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("Leap Year")
else:
    print("Not a Leap Year")

# Task 7: simple calculator
a = float(input("First number: "))
op = input("Operator (+ - * / %): ").strip()
b = float(input("Second number: "))

if op == "+":
    print(f"Result: {a + b}")
elif op == "-":
    print(f"Result: {a - b}")
elif op == "*":
    print(f"Result: {a * b}")
elif op in ("/", "%") and b == 0:
    print("Cannot divide by zero")
elif op == "/":
    print(f"Result: {a / b}")
elif op == "%":
    print(f"Result: {a % b}")
else:
    print("Invalid operator")

# Task 8: Triangle type
a = float(input("Side 1: "))
b = float(input("Side 2: "))
c = float(input("Side 3: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Not a triangle")

# Task 9: Electricity bill
units = int(input("Units consumed: "))

if units < 0:
    print("Invalid units")
else:
    if units <= 100:
        bill = units * 10
    elif units <= 200:
        bill = 100 * 10 + (units - 100) * 15
    else:
        bill = 100 * 10 + 100 * 15 + (units - 200) * 20

    print(f"Total bill: Rs. {bill}")