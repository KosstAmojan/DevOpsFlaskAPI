from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/health", methods=["GET"])
def health_check():
    # Basic liveness check
    return jsonify({"status": "healthy"}),200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)