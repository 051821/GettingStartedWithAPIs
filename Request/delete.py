import requests

# Get all users
users = requests.get("https://jsonplaceholder.typicode.com/users").json()

# Find user with name "Alice"
alice_users = [user for user in users if user.get("name") == "Alice"]

if alice_users:
    alice_id = alice_users[0]["id"]  # get her ID
    # Now delete by ID
    res = requests.delete(f"https://jsonplaceholder.typicode.com/users/{alice_id}")
    print("Deleted Alice with ID:", alice_id, "Status:", res.status_code)
else:
    print("No user named Alice found")
