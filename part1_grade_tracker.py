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