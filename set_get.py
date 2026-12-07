import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)
# this is for the data storing .
r.set("Name","Arijit Chakraborty")
name = r.get("Name")
print("Name: ",name)