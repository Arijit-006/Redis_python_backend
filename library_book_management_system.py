
import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

# Clear previous data
r.delete("books")
# Adding five books
r.lpush("books","Python Programming","Java Basics","Machine Learning","Data Science","Web Development")
# Removing the first book
first_book = r.lpop("books")
print("Removed first book:", first_book)
# Removing the last book
last_book = r.rpop("books")
print("Removed last book:", last_book)
# Displaying all remaining books
print("Remaining books:", r.lrange("books", 0, -1))
# Displaying total number of books
total_books = r.llen("books")
print("Total number of books:", total_books)
