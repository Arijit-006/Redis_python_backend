import redis

r = redis.Redis(
    host = "localhost",
    port=6379,
    db=0,
    decode_responses=True
)
r.delete("coustomers")
# adding coustomer
coustomer = r.rpush("coustomers","Arijit","Arkadip","Sudip","Sunny da","Jeet")
# displaying all coustomers
print("coustomer names are: ",r.lrange("coustomers",0,-1))
# removing the first coustomer from the queue
remove = r.lpop("coustomers")
print("removed coustomer name is:",remove)
# adding a new coustomer
r.rpush("coustomers","Babai")
print("Adding new coustomer successfully..",r.lrange("coustomers",0,-1))
# displaying the updated queue
print("Updated queue:",r.lrange("coustomers",0,-1))