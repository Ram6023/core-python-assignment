# performance_tracker.py

def calculate_average(students):
    """Return a dictionary of average marks per student."""
    averages = {}
    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        averages[name] = round(avg, 2)
    return averages


def find_top_performer(averages):
    """Identify the top performer based on average marks."""
    top_student = max(averages, key=averages.get)
    return top_student


# Example
if __name__ == "__main__":
    students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
    averages = calculate_average(students)
    print("Average Marks:", averages)
    print("Top Performer:", find_top_performer(averages))
