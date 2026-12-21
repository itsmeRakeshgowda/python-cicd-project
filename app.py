from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "1. The Universe loves, guides and blesses me with endless opportunities and happiness.

2. I am a successful AWS DevOps Engineer, earning ₹1 lakh+ monthly with recognition and work-life balance.

3. I am wealthy, muscular, healthy, confident, emotionally mature and mentally peaceful.

4. I am blessed with a loving partner, building generational wealth, fulfilling parents' dreams and travelling together.

5. I am respected, admired and surrounded by love, freedom, adventure, abundance and peace."


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
