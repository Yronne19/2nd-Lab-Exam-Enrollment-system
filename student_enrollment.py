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
    
    def view_all_students(self):
        return [
            {key: value for key, value in student.items() if key != "subjects"}
            for student in sorted(
                self.students.values(),
                key=lambda item: (item["name"], item["id"])
            )
        ]

    
    def enroll_student(self, student_id, subject_code, subject_name, units):
        student_id = str(student_id).strip()
        subject_code = subject_code.strip().upper()
        subject_name = subject_name.strip().title()

        if student_id not in self.students:
            raise ValueError("Student not found.")

        if not subject_code or not subject_name:
            raise ValueError("Subject information is required.")

        if units <= 0:
            raise ValueError("Units must be greater than zero.")

        student = self.students[student_id]

        for subject in student["subjects"]:
            if subject["code"] == subject_code:
                raise ValueError("Student is already enrolled in this subject.")

        student["subjects"].append({
            "code": subject_code,
            "name": subject_name,
            "units": units
        })

        return True

    def drop_subject(self, student_id, subject_code):
        student_id = str(student_id).strip()
        subject_code = subject_code.strip().upper()

        if student_id not in self.students:
            raise ValueError("Student not found.")

        student = self.students[student_id]

        for subject in student["subjects"]:
            if subject["code"] == subject_code:
                student["subjects"].remove(subject)
                return True
        raise ValueError("Subject not found in student's enrollment.")

    def search_student(self, query):
        query = str(query).strip().lower()

        results = []

        for student_id, student in self.students.items():
            if (
                query in student_id.lower()
                or query in student["name"].lower()
            ):
                results.append({
                    "student_id": student_id,
                    **student
                })

        return results

    
    def view_enrollment_summary(self, student_id):
        student_id = str(student_id).strip()

        if student_id not in self.students:
            raise ValueError("Student not found.")

        student = self.students[student_id]
        subjects = student["subjects"]

        total_units = 0

        for subject in subjects:
            total_units += subject["units"]

        return {
            "student_id": student_id,
            "student_name": student["name"],
            "subjects": subjects.copy(),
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
            
            elif choice == "3":
                student_id = input("Student ID: ")
                code = input("Subject code: ")
                name = input("Subject name: ")
                units = float(input("Units: "))
                system.enroll_student(student_id, code, name, units)
                print("Student enrolled successfully!")

            elif choice == "4":
                student_id = input("Student ID: ")
                code = input("Subject code to drop: ")
                system.drop_subject(student_id, code)
                print("Subject dropped successfully!")

            elif choice == "5":
                query = input("Enter student ID or name: ")

                results = system.search_student(query)

                if not results:
                    print("No matching student found.")
                else:
                    for student in results:
                        print(f'{student["id"]} | {student["name"]} | 'f'{student["course"]} | Year {student["year_level"]}')

            elif choice == "6":
                student_id = input("Enter student ID: ")

                summary = system.view_enrollment_summary(student_id)

                print("\nSTUDENT ENROLLMENT SUMMARY")
                print("Student:", summary["student_name"])
                print("Student ID:", summary["student_id"])

                if not summary["subjects"]:
                    print("No enrolled subjects.")
                else:
                    for subject in summary["subjects"]:
                        print(f'{subject["code"]} | {subject["name"]} | 'f'{subject["units"]} units')

                print("Total Units:", summary["total_units"])
                    
            elif choice == "7":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Please select 1-7.")

        except ValueError as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
