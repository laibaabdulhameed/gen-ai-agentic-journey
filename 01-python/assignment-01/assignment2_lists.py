# Task 1:Create a list of 5 fruits. Print the first and last fruit, add mango
# at the end, insert apple at index 1, then print the final list and its length.
fruits = ["Apple","Kiwi","Avacado","Dragon Fruit","Banana"]
first = fruits[0]
last = fruits[-1]
print(f"First Fruit: {first} \nLast Fruit: {last}")
fruits.append("Mango")
fruits.insert(1,"Apple")
print(f"Final List: {fruits}\nLength: {len(fruits)}")

# Task 2: Sum and average
marks = [78, 85, 62, 90, 71]
total = sum(marks)
average = round(total/len(marks),2)
highest = max(marks)
lowest = min(marks)
print(f"Total Marks:{total}\nAverage:{average}\nHighest:{highest}\nLowest:{lowest}")

# Task 3:Even and odd split
nums = [12, 7, 33, 40, 18, 5, 21]
even = []
odd = []
for num in nums:
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
print(f"Odd Numbers: {odd} \nEven Numbers: {even}")

# Task 4:. Remove duplicates
items = [3, 5, 3, 8, 5, 9, 1, 8]
new_items = []
for item in items:
    if item in new_items:
        pass
    else:
        new_items.append(item)
print(f"New List: {new_items}")

# Task 5:Second largest
numbers = [45, 12, 89, 67, 89, 23]
largest = max(numbers)
second_largest = float("-inf")
for num in numbers:
    if (num < largest) and (num > second_largest):
        second_largest = num

print(f"Second Largest: {second_largest}") 

# Task 6:Shopping list
items = []
while True:
    item = input("Enter item: ").strip()
    exit_point = item.lower()
    if exit_point == "done":
        break
    elif item == " ":
        pass
    else:
        items.append(item)

for i, item in enumerate(items):
    print(f"{i+1}. {item}")

# Task 7:Common elements
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common_elements = []
for i in a:
    if i in b:
        common_elements.append(i)
print(common_elements)

# Task 8: List comprehension
square = [x*x for x in range(1,10)]
nums = [x for x in range(1,50) if x%7==0]
names = ["ali","sara", "ahmed"]
new_names = [name.upper() for name in names]
print(f"Square of numbers: {square}")
print(f"Numbers divisible by 7: {nums}")
print(new_names)

# Task 9: print each student’s name and marks, then print the name of the topper and the class average
students = [["Ali", 85], ["Sara", 92], ["Usman",78], ["Ayesha", 95]]
marks = []
for j in students:
    print(f"Name: {j[0]} , Marks: {j[1]}")
    marks.append(j[1])
    
average = round(sum(marks)/len(marks),2)
print(f"Average: {average}")

# finding and displaying topper name
for i in students:
    if max(marks) == i[1]:
            print(f"Topper: {i[0]} ({i[1]})")

# Task 10: Reverse [1, 2, 3, 4, 5] using a loop. Do not use reverse() or [::-1]
nums = [1, 2, 3, 4, 5]
for i in range(len(nums)-1,-1,-1):
    print(nums[i])
