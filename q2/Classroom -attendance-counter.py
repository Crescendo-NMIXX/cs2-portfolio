# Display the program title
print("Classroom Attendance Counter")

# Create a list containing the attendance records
attendance = [
    "Present", "Absent", "Present",
    "Present", "Absent", "Present" ]

# Use a for loop to display each student's attendance
# len() gets the total number of records
# range() generates the student numbers
for i in range(len(attendance)):
    print("Student", i + 1, ":", attendance[i])

# This counts how many students are present
present = attendance.count("Present")

# This counts how many students are absent
absent = attendance.count("Absent")

# This gets the total number of students
total = len(attendance)

# This displays the attendance summary
print("\nAttendance Summary")
print("Total Students:", total)
print("Present:", present)
print("Absent:", absent)
