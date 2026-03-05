''' 
REST-API 
REST = Representational State Transfer
It’s a set of rules for designing APIs.
Uses HTTP methods to perform actions on resources.
'''

'''
GET     /books         → list all books
POST    /books         → create a new book
GET     /books/5       → get book with id=5
PUT     /books/5       → update book with id=5
DELETE  /books/5       → delete book with id=5

'''
'''
from flask import Flask, jsonify

# Create a Flask app instance
app = Flask(__name__)

# Define a route: http://127.0.0.1:5000/first
@app.route('/')
def home():
    return jsonify({"message": "Welcome to Flask API! Go to /first"})

@app.route('/first', methods=['GET'])
def hello():
    # Return JSON response
    return jsonify({"message": "First Page"})

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
'''


from flask import Flask, jsonify ,request
import requests
app = Flask(__name__)

#fake database
data = [
    {
        "id": 1,
        "name": "Alice Johnson",
        "username": "alicej",
        "email": "alice@example.com",
        "address": {
            "street": "Maple Avenue",
            "suite": "Apt. 42",
            "city": "Wonderland",
            "zipcode": "12345-6789",
            "geo": {
                "lat": "37.7749",
                "lng": "-122.4194"
            }
        },
        "phone": "555-123-4567",
        "website": "alicewonder.dev",
        "company": {
            "name": "WonderTech Inc.",
            "catchPhrase": "Innovating through curiosity",
            "bs": "explore next-gen adventures"
        }
    }
]

@app.route('/')
def home():
    return jsonify({"message": "This is my first page"})

#Get all book
@app.route('/users', methods = ['GET'])
def get_users():
    url = "https://jsonplaceholder.typicode.com/users"
    res = requests.get(url)
    data1 = res.json()
    return jsonify(data1)

# Add a new user (both locally and to JSONPlaceholder)
@app.route('/new', methods=['GET', 'POST'])
def new_user():
    if request.method == 'POST':      #Represents the incoming HTTP request to your Flask server.
        new_user = request.get_json()  #This line is used in Flask to read JSON data sent by a client in a POST request.
        if not new_user:
            return jsonify({"error": "No user data provided"}), 400

        # Add to local DB
        data.append(new_user)

        # Send to JSONPlaceholder (fake API)
        url = "https://jsonplaceholder.typicode.com/users"
        requests.post(url, json=new_user)


    # If GET, return local DB (all posted users)
    elif request.method == 'GET':
        return jsonify({"local_data": data})

if __name__ == '__main__':
    app.run(debug = True)