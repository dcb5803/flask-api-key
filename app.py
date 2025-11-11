from flask import Flask, request, jsonify

app = Flask(__name__)

# Set your custom API key here
API_KEY = "mysecretapikey123"

@app.route("/")
def hello_world():
    # Check API key from request headers
    key = request.headers.get("x-api-key")
    if key != API_KEY:
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify({"message": "Hello, World!"})

if __name__ == "__main__":
    app.run()
