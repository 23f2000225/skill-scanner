from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Skill Scanner API is running."


@app.route("/scan", methods=["POST"])
def scan():

    data = request.get_json(force=True)

    skill = data.get("skill", "")

    categories = []

    return jsonify({
        "categories": categories
    })


if __name__ == "__main__":
    app.run(debug=True)