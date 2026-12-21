from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return (
        "Hello from the Python CI/CD Pipeline! "
        "good to know that you are testing it very well"
    )


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
