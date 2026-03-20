class Gradebook:
    def __init__(self) -> None:
        self.students: dict[str, dict[str, list[float]]] = {}

    def add_student(self, name: str) -> None:
        if name not in self.students:
            self.students[name] = {}

    def add_grade(self, student_name: str, subject: str, grade: float) -> None:
        if student_name not in self.students:
            self.add_student(student_name)

        student_subjects = self.students[student_name]
        if subject not in student_subjects:
            student_subjects[subject] = []
        student_subjects[subject].append(float(grade))

    def get_gpa(self, student_name: str) -> float:
        if student_name not in self.students:
            return 0.0

        grades = [
            grade
            for subject_grades in self.students[student_name].values()
            for grade in subject_grades
        ]
        if not grades:
            return 0.0
        return sum(grades) / len(grades)

    def get_top_students(self, n: int = 5) -> list[tuple[str, float]]:
        ranking = [(name, self.get_gpa(name)) for name in self.students]
        ranking.sort(key=lambda pair: pair[1], reverse=True)
        return ranking[:n]

    def get_failing_students(self, threshold: float = 3.0) -> list[str]:
        return [
            name for name in self.students if self.get_gpa(name) < float(threshold)
        ]

    def get_subject_average(self, subject: str) -> float:
        grades = []
        for student_subjects in self.students.values():
            grades.extend(student_subjects.get(subject, []))
        if not grades:
            return 0.0
        return sum(grades) / len(grades)

    def get_student_report(self, student_name: str) -> dict:
        if student_name not in self.students:
            return {
                "student": student_name,
                "subjects": {},
                "gpa": 0.0,
            }
        return {
            "student": student_name,
            "subjects": self.students[student_name],
            "gpa": self.get_gpa(student_name),
        }