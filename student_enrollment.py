"""Simple in-memory student enrollment system.

Features:
1. Add a student (ID, name, course, year level)
2. View all students
3. Enroll a student in a subject
4. Drop a subject
5. Search students by ID or name
6. View a student's subjects and total enrolled units
"""

class EnrollmentSystem:
    def __init__(self):
        self.students = {}
        self.subjects = {}

    def add_student(self, student_id, name, course, year_level):
        student_id = str(student_id).strip()
        name = " ".join(str(name).split()).title()
        course = " ".join(str(course).split()).upper()

        if not student_id or not name or not course:
            raise ValueError("Student ID, name, and course are required.")
        if student_id in self.students:
            raise ValueError(f"Student ID {student_id} already exists.")
        if not isinstance(year_level, int) or not 1 <= year_level <= 6:
            raise ValueError("Year level must be an integer from 1 to 6.")

        self.students[student_id] = {
            "id": student_id,
            "name": name,
            "course": course,
            "year_level": year_level,
            "subjects": []
        }
        return self.students[student_id].copy()


def main():
    system = EnrollmentSystem()

    print("=== STUDENT REGISTRATION ===")

    student_id = input("Student ID: ")
    name = input("Student Name: ")
    course = input("Course: ")

    try:
        year_level = int(input("Year Level: "))
        system.add_student(student_id, name, course, year_level)
    except ValueError:
        print("Please enter a valid year level.")


if __name__ == "__main__":
    main()
