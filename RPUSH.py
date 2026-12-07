import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

r.delete("fruits")

# LPUSH
# r.lpush("fruits", "Apple", "Mango", "Banana")

# # RPUSH
r.rpush("fruits", "Orange", "Grapes")

# # L_pop
# removed = r.lpop("fruits")
# print("Removed:",removed)

# # R_pop
# removed = r.rpop("fruits")
# print("Removed:",removed)

# L_length
# length = r.llen("fruits")
# print("Total length:",length)

# # print("Lenght: ",r.lrange("fruits", 0, -1))

# deleting all odd datas
r.delete("students")

# Creating the students
students = r.lpush("student_name","Arijit","Arkadip","Sunny da","Jeet","Arunaditya")

# Displaying the students
print("Total students added:", students)

# Display total number of students
students_length = r.llen("student_name")
print("Total number of students:", students_length)

# Display original student list
print("Original student list:", r.lrange("student_name", 0, -1))

# Remove the first student
removed = r.lpop("student_name")
print("Removed student:", removed)

# Display updated student list
print("Updated student list:", r.lrange("student_name", 0, -1))
