
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]


class Student:
    def __init__(self, sid, scores):
        self.sid = sid
        self.scores = scores

    def average(self):
        return sum(self.scores) / len(self.scores)

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


students = []

for record in records:
    student = Student(record[0], record[1:])
    students.append(student)

student_averages = []

for student in students:
    avg = student.average()
    student_averages.append(avg)

    print(f"{student.sid} - Average: {avg:.2f} - {student.status()}")

class_average = sum(student_averages) / len(student_averages)
print(f"Class Average: {class_average:.2f}")
