'''
requests.get(url) → Sends a GET request.
status_code → Tells if it worked (200 = success). 
text → Raw response as a string. 
.json() → Converts JSON into a Python dictionary.
requests is a Python library for sending HTTP requests (GET, POST, PUT, DELETE) to websites or APIs.

Main Functions in requests
requests.get(url) → Get data.
requests.post(url, data={...}) → Send new data.
requests.put(url, data={...}) → Update data.
requests.delete(url) → Delete data.

'''

import requests # library to make HTTP request

url = "https://api.github.com/users/octocat"

res = requests.get(url)
print("status Code:", res.status_code)

# Step 4: Get the data (API response in JSON format)
data = res.json()

# Step 5: Print the data
#print("API Response:", data)

# Step 6: Access specific fields
print("Username:", data["login"])
print("User ID:", data["id"])
print("Number of Public Repos:", data["public_repos"])