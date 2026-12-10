from calculate import calculate_average
from student_data import get_students

students = get_students()
average = calculate_average(students)

print(f"Class average: {average:.1f}")