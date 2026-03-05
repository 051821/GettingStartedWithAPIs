import requests

data = {"name": "Alice", "age": 26}

 # URL of the user to update (fake, for example id=1)
url = "https://jsonplaceholder.typicode.com/users/1"
res = requests.put(url,json = data)
update = res.json()

print("Status Code:", res.status_code)
print("Updated User:", update)


# import requests

# # URL of the user to delete (fake, for example id=11)
# url = "https://jsonplaceholder.typicode.com/users/11"

# res_delete = requests.delete(url)

# print("Status Code:", res_delete.status_code)  # Should be 200 or 204
# print("Response Text:", res_delete.text)       # Usually empty
