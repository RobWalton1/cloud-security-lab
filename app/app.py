from flask import Flask, request, jsonify

app = Flask(__name__)

# ❌ Hardcoded users (bad)
USERS = {
    "rob": "password123",
    "admin": "adminpass"
}

# ❌ Hardcoded secret (bad)
SECRET_KEY = "supersecret123"

@app.route("/")
def home():
    return "Insecure Flask App"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username in USERS and USERS[username] == password:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"}), 401

@app.route("/data")
def data():
    # ❌ No authentication check at all (bad)
    return jsonify({"data": "Sensitive information!"})

if __name__ == "__main__":
    app.run(debug=True)
