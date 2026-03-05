import requests

# Create user (fake)
data = {"name": "Alice", "age": 25}
res2 = requests.post("https://jsonplaceholder.typicode.com/users", json=data)  #sice this API has list of directory it wont work like previous
# so we have to add index while 

print("Status Code:", res2.status_code)   # 201 Created
print("Response JSON:", res2.json())      # Fake created user

# Get all users
# This is a LIST
url = "https://jsonplaceholder.typicode.com/users"
# to querries all data 
params = {"username" : "Bret"}
res = requests.get(url,params = params)
print("Filterd : ", res.json())# This is a LIST
data_list = []
# Loop through all users

res1 = requests.get(url)
users = res1.json()
for user in users:
    print(user["id"], "->", user["username"])

for user in users:
    data_list.append({
        "ID": user["id"],
        "Username": user["username"],
        "Email": user["email"],
        "City": user["address"]["city"]
    })
import pandas as pd

df = pd.DataFrame(data_list)
print(df.head())
# Access the first user's username
print("First User's Username:", users[0]["username"])
