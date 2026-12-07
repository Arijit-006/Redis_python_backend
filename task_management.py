
import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)
# Clear previous tasks
r.delete("tasks")
# Adding five tasks
r.lpush(
    "tasks","Complete Python","Learn Redis","Practice FastAPI","Build a project","Update GitHub")
# Display all tasks
print("All Tasks:", r.lrange("tasks", 0, -1))

# Count the total tasks
total_tasks = r.llen("tasks")
print("Total Tasks:", total_tasks)

# Remove the first completed task
completed_task = r.lpop("tasks")
print("Completed Task:", completed_task)

# Display remaining tasks
print("Remaining Tasks:", r.lrange("tasks", 0, -1))
