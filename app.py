from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>My Dream Life ✨</h1>
    <p>The Universe loves, guides and blesses me.</p>
    <p>I am a successful AWS DevOps Engineer earning ₹1L+ monthly.</p>
    <p>I am wealthy, muscular, healthy, confident and peaceful.</p>
    <p>I share love, build wealth, fulfil my parents' dreams and travel with my partner.</p>
    <p>I am respected, admired and blessed with freedom, adventure and abundance.</p>
    <h3>I believe, I receive, I work hard and I become. ❤️</h3>
    """


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
