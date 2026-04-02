raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    clean_name = student["name"].strip().title()
    roll_no = int(student["roll"])
    marks_parts = student["marks_str"].split(", ")
    marks_list = [int(mark) for mark in marks_parts]

    name_words = clean_name.split()
    is_valid = True

    for word in name_words:
        if not word.isalpha():
            is_valid = False
            break

    if is_valid:
        print(f"{clean_name} : ✓ Valid name")
    else:
        print(f"{clean_name} : ✗ Invalid name")

    cleaned_student = {
        "name": clean_name,
        "roll": roll_no,
        "marks": marks_list
    }

    cleaned_students.append(cleaned_student)

    print("=" * 32)
    print(f"Student : {clean_name}")
    print(f"Roll No : {roll_no}")
    print(f"Marks   : {marks_list}")
    print("=" * 32)

for student in cleaned_students:
    if student["roll"] == 103:
        print(student["name"].upper())
        print(student["name"].lower())

     # ---------------- TASK 2 ----------------   
     
student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print("\nMarks Report for", student_name)
print("-" * 40)

for i in range(len(subjects)):
    subject = subjects[i]
    mark = marks[i]

    if 90 <= mark <= 100:
        grade = "A+"
    elif 80 <= mark <= 89:
        grade = "A"
    elif 70 <= mark <= 79:
        grade = "B"
    elif 60 <= mark <= 69:
        grade = "C"
    else:
        grade = "F"

    print(f"{subject}: {mark} -> {grade}")

total_marks = sum(marks)
average_marks = round(total_marks / len(marks), 2)

print("-" * 40)
print(f"Total Marks   : {total_marks}")
print(f"Average Marks : {average_marks}")

highest_mark = max(marks)
lowest_mark = min(marks)

highest_index = marks.index(highest_mark)
lowest_index = marks.index(lowest_mark)

print(f"Highest Scoring Subject : {subjects[highest_index]} ({highest_mark})")
print(f"Lowest Scoring Subject  : {subjects[lowest_index]} ({lowest_mark})")

new_subject_count = 0

while True:
    subject_name = input("\nEnter subject name (or type 'done' to stop): ")

    if subject_name.lower() == "done":
        break

    marks_input = input(f"Enter marks for {subject_name} (0-100): ")

    if not marks_input.isdigit():
        print("Warning: Invalid input. Please enter numeric marks only.")
        continue

    marks_value = int(marks_input)

    if marks_value < 0 or marks_value > 100:
        print("Warning: Marks should be between 0 and 100.")
        continue

    subjects.append(subject_name)
    marks.append(marks_value)
    new_subject_count += 1

    print(f"{subject_name} added successfully.")

updated_average = round(sum(marks) / len(marks), 2)

print("\n" + "-" * 40)
print(f"New subjects added : {new_subject_count}")
print(f"Updated Average    : {updated_average}")

# ---------------- TASK 3 ----------------

class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma", [55, 68, 49, 72, 61]),
    ("Priya Nair", [91, 85, 88, 94, 79]),
    ("Karan Mehta", [40, 55, 38, 62, 50]),
    ("Sneha Pillai", [75, 80, 70, 68, 85]),
]

pass_count = 0
fail_count = 0
topper_name = ""
topper_average = 0
sum_of_averages = 0

print("\nName              | Average | Status")
print("----------------------------------------")

for name, student_marks in class_data:
    average = round(sum(student_marks) / len(student_marks), 2)

    if average >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    print(f"{name:<17} | {average:^7.2f} | {status}")

    sum_of_averages += average

    if average > topper_average:
        topper_average = average
        topper_name = name

class_average = round(sum_of_averages / len(class_data), 2)

print("----------------------------------------")
print(f"Passed Students : {pass_count}")
print(f"Failed Students : {fail_count}")
print(f"Class Topper    : {topper_name} ({topper_average:.2f})")
print(f"Class Average   : {class_average:.2f}")

# ---------------- TASK 4 ----------------

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()
print("\nStripped Essay:")
print(clean_essay)

title_essay = clean_essay.title()
print("\nTitle Case:")
print(title_essay)

python_count = clean_essay.count("python")
print("\nCount of 'python':")
print(python_count)

replaced_essay = clean_essay.replace("python", "Python 🐍")
print("\nReplaced Essay:")
print(replaced_essay)

sentences = clean_essay.split(". ")
print("\nSentence List:")
print(sentences)

print("\nNumbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    if not sentence.endswith("."):
        sentence = sentence + "."
    print(f"{i}. {sentence}")