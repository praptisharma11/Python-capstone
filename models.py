class InvalidStudentDataError(Exception):
    """Raised when student information or marks are invalid."""


class Student:
    def __init__(self, roll_no, name, attendance, subject_marks):
        if not str(roll_no).strip():
            raise InvalidStudentDataError("Roll number cannot be empty.")
        if not str(name).strip():
            raise InvalidStudentDataError("Student name cannot be empty.")
        try:
            attendance = float(attendance)
            marks = {str(k): float(v) for k, v in subject_marks.items()}
        except (TypeError, ValueError):
            raise InvalidStudentDataError("Attendance and marks must be numbers.")

        if not 0 <= attendance <= 100:
            raise InvalidStudentDataError("Attendance must be between 0 and 100.")
        if not marks or any(not 0 <= mark <= 100 for mark in marks.values()):
            raise InvalidStudentDataError("Each subject mark must be between 0 and 100.")

        self.roll_no = str(roll_no).strip()
        self.name = str(name).strip()
        self.attendance = attendance
        self.__subject_marks = marks  # Encapsulation: private attribute

    @property
    def subject_marks(self):
        return self.__subject_marks.copy()

    def total_marks(self):
        return sum(self.__subject_marks.values())

    def average_marks(self):
        return self.total_marks() / len(self.__subject_marks)

    def grade(self):
        """Base grading method; child classes override it (polymorphism)."""
        average = self.average_marks()
        if average >= 90:
            return "A"
        if average >= 75:
            return "B"
        if average >= 60:
            return "C"
        if average >= 40:
            return "D"
        return "F"

    def category(self):
        return "Student"

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "student_type": self.category(),
            "attendance": self.attendance,
            "subject_marks": self.subject_marks,
            "total": round(self.total_marks(), 2),
            "average": round(self.average_marks(), 2),
            "grade": self.grade()
        }


class UGStudent(Student):
    """Undergraduate grading scheme."""
    def grade(self):
        average = self.average_marks()
        if average >= 85:
            return "A"
        if average >= 70:
            return "B"
        if average >= 55:
            return "C"
        if average >= 40:
            return "D"
        return "F"

    def category(self):
        return "UG"


class PGStudent(Student):
    """Postgraduate grading scheme."""
    def grade(self):
        average = self.average_marks()
        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 50:
            return "D"
        return "F"

    def category(self):
        return "PG"


def recursive_average(nested_marks):
    """Recursively average marks stored in nested lists/tuples."""
    values = []

    def collect(items):
        for item in items:
            if isinstance(item, (list, tuple)):
                collect(item)
            else:
                values.append(float(item))

    collect(nested_marks)
    if not values:
        return 0.0
    return sum(values) / len(values)
