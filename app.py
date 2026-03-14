from flask import Flask, render_template, request, jsonify
from db import users, performance, feedback
from ai_utils import generate_questions, chatbot_answer, evaluate

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/onboarding", methods=["GET", "POST"])
def onboarding():
    if request.method == "POST":
        users.insert_one({
            "name": request.form["name"],
            "exam": request.form["exam"]
        })
        return render_template("test.html")
    return render_template("onboarding.html")


@app.route("/diagnostic", methods=["POST"])
def diagnostic():
    data = request.json
    questions = generate_questions(
        data["exam"], data["topic"], "mixed", 5
    )
    return jsonify(questions)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    reply = chatbot_answer(data["question"], data["topic"])
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
