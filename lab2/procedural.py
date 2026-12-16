
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]

def average(record):
    return sum(record[1:]) / 3


def summary(records):
    student_averages = []

    for record in records:
        sid = record[0]
        avg = average(record)
        student_averages.append(avg)

        status = "PASSED" if avg >= 75 else "FAILED"

        print(f"{sid} - Average: {avg:.2f} - {status}")

    class_average = sum(student_averages) / len(student_averages)
    print(f"Class Average: {class_average:.2f}")


summary(records)
