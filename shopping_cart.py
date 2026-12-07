import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)
r.delete("product")
# Adding the products
products = r.lpush("product","Mobile","Laptop","Mouse","Mechanical keyboard")
print("Products are:",r.lrange("product", 0, -1))
# adding a new products at the end
new_product = r.rpush("product","Charger")
print("The new product is:",r.lrange("product", 0, -1))
# removing the first product
remove = r.lpop("product")
print("removed product is:",remove)
# displaying the remaning product
print("Remening products: ",r.lrange("product",0,-1))