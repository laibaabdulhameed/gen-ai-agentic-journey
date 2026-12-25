# Task 1: Student Profile
student = {
    "name": "Laiba",
    "age": 21,
    "city": "Attock"
}
student["city"] = "Haripur"
student["batch"] = "Spring2025"
for key,value in student.items():
    print(f"{key} : {value}")

# Task 2: Safe access
person = {"name": "Ali", "age": 22}
print(person.get("name", "Not available"))
print(person.get("email", "Not available"))

# Task 3:Loop through items
prices = {"apple": 250, "banana": 120,"mango": 300}
for fruit,price in prices.items():
    print(f"{fruit}: Rs.{price}")

# Task 4:Total bill
prices = {"apple": 250, "banana": 120,"mango": 300}
cart = {"apple": 2,"mango": 3}
total = 0

for fruit,price in prices.items():
    for item,quantity in cart.items():
        if fruit == item:
            total += price*quantity

print(f"Total bill: Rs. {total}")

# Task 5:Word frequency
sentence = input("Your sentence: ").strip()
word_count = {}

# storing the words in a list and loop over it
words = sentence.split()
for word in words:
    if word not in word_count:
        word_count[word] = 1
    else:
       word_count[word] += 1

for word, count in word_count.items():
    print(f"{word}:{count}")

# Task 6:Phone book
phone = {}

def add_contact(name, number):
    if not name or not number:
        print("Name and number can't be empty.")
    elif number in phone.values():
        print("Number already saved.")
    elif name in phone:
        print("Name already saved.")
    else:
        phone[name] = number
        print("Contact added.")

def search_contact(name):
    print(phone.get(name, "Contact not found."))

def delete_contact(name):
    if name in phone:
        del phone[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")

def show_all():
    if not phone:
        print("Phone book is empty.")
    for name, number in phone.items():
        print(f"{name}: {number}")

while True:
    print("\n1. Add contact\n2. Search contact\n3. Delete contact\n4. Show all\n5. Exit")
    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        name = input("Name: ").strip().title()
        number = input("Phone number: ").strip()
        add_contact(name, number)
    elif choice == "2":
        search_contact(input("Name: ").strip().title())
    elif choice == "3":
        delete_contact(input("Name: ").strip().title())
    elif choice == "4":
        show_all()
    elif choice == "5":
        break
    else:
        print("Invalid option.")

# Task 7: Invert a dictionary
codes = {"PK": "Pakistan","SA": "Saudi Arabia", "AE": "UAE"}
inverted_dict = {}
for key, value in codes.items():
    inverted_dict[value] = key

print(inverted_dict)

# Task 8: Merge marks
term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}
merged = term1.copy()
for subject, marks in term2.items():
    if subject in merged:
        merged[subject] += marks
    else:
        merged[subject] = marks

print(merged)

# Task 9: Nested dicts
students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65},
}

best_name = ""
best_average = 0
low_students = []

for name, subjects in students.items():
    total_marks = 0

    for subject, mark in subjects.items():
        total_marks += mark
        if mark < 60 and name not in low_students:
            low_students.append(name)

    average = round(total_marks / len(subjects), 2)
    print(f"{name}: {average}")

    if average > best_average:
        best_name = name
        best_average = average

print(f"Highest average: {best_name} ({best_average})")
print(f"Scored below 60: {', '.join(low_students)}")