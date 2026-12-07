students = r.lpush("student_name","Arijit","Arkadip","Sunny da","Jeet","Arunaditya")

# # Displaying the students
# print("Total students added:", students)

# # Display total number of students
# students_length = r.llen("student_name")
# print("Total number of students:", students_length)

# # Display original student list
# print("Original student list:", r.lrange("student_name", 0, -1))

# # Remove the first student
# removed = r.lpop("student_name")
# print("Removed student:", removed)

# # Display updated student list
# print("Updated student list:", r.lrange("student_name", 0, -1))
