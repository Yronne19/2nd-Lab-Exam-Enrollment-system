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

    # Feature 2: View all students
    def view_all_students(self):
        return [
            {key: value for key, value in student.items() if key != "subjects"}
            for student in sorted(
                self.students.values(),
                key=lambda item: (item["name"], item["id"])
            )
        ]

    # Feature 3: Enroll a student in a subject
    def enroll_student(self, student_id, subject_code, subject_name, units):
        student_id = str(student_id).strip()
        subject_code = str(subject_code).strip().upper()
        subject_name = " ".join(str(subject_name).split()).title()

        if student_id not in self.students:
            raise KeyError(f"Student ID {student_id} was not found.")
        if not subject_code or not subject_name:
            raise ValueError("Subject code and name are required.")
        if not isinstance(units, (int, float)) or isinstance(units, bool) or units <= 0:
            raise ValueError("Units must be a positive number.")

        student = self.students[student_id]
        if any(subject["code"] == subject_code for subject in student["subjects"]):
            raise ValueError(f"Student is already enrolled in {subject_code}.")

        subject = {
            "code": subject_code,
            "name": subject_name,
            "units": units
        }
        student["subjects"].append(subject)
        self.subjects.setdefault(subject_code, {
            "code": subject_code,
            "name": subject_name,
            "units": units
        })
        return subject.copy()

    # Feature 4: Drop a subject
    def drop_subject(self, student_id, subject_code):
        student_id = str(student_id).strip()
        subject_code = str(subject_code).strip().upper()

        if student_id not in self.students:
            raise KeyError(f"Student ID {student_id} was not found.")

        student = self.students[student_id]
        for index, subject in enumerate(student["subjects"]):
            if subject["code"] == subject_code:
                dropped = student["subjects"].pop(index)
                return dropped.copy()

        raise KeyError(f"Student is not enrolled in {subject_code}.")

    # Feature 5: Search by exact ID or partial name (case-insensitive)
    def search_student(self, query):
        query = " ".join(str(query).split()).casefold()
        if not query:
            return []

        matches = []
        for student in self.students.values():
            if query == student["id"].casefold() or query in student["name"].casefold():
                matches.append({
                    key: value for key, value in student.items()
                    if key != "subjects"
                })
        return sorted(matches, key=lambda item: (item["name"], item["id"]))

    # Feature 6: View enrolled subjects and total units
    def view_enrollment_summary(self, student_id):
        student_id = str(student_id).strip()
        if student_id not in self.students:
            raise KeyError(f"Student ID {student_id} was not found.")

        student = self.students[student_id]
        subjects = [subject.copy() for subject in student["subjects"]]
        total_units = sum(subject["units"] for subject in subjects)
        return {
            "student_id": student_id,
            "student_name": student["name"],
            "subjects": subjects,
            "total_units": total_units
        }


def main():
    system = EnrollmentSystem()

    while True:
        print("\n================================")
        print("     STUDENT ENROLLMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Enroll Student in Subject")
        print("4. Drop a Subject")
        print("5. Search Student")
        print("6. View Enrolled Subjects and Total Units")
        print("7. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                student_id = input("Student ID: ")
                name = input("Student Name: ")
                course = input("Course: ")
                year_level = int(input("Year Level: "))

                system.add_student(student_id, name, course, year_level)
            elif choice == "2":
                students = system.view_all_students()

                if not students:
                    print("No students registered.")
                else:
                    print("\n--- STUDENT LIST ---")
                    for student in students:
                        print(
                            f'{student["id"]} | 'f'{student["name"]} | 'f'{student["course"]} | ' f'Year {student["year_level"]}')
            elif choice == "7":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Please select 1-7.")

        except ValueError as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
