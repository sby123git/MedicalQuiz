from flask import Flask, jsonify
from question_loader import load_questions
from statistics_manager import get_statistics
import random


app = Flask(__name__)


# 載入題庫

questions = load_questions()



@app.route("/")
def home():

    return """
    <h1>
    Medical Quiz API
    </h1>

    <p>
    API is running
    </p>
    """



@app.route("/api/questions")
def get_questions():

    return jsonify(
        questions
    )



@app.route("/api/random")
def random_question():

    q = random.choice(
        questions
    )

    return jsonify(
        q
    )



@app.route("/api/statistics")
def statistics():

    return jsonify(
        get_statistics()
    )



if __name__=="__main__":

    app.run(
        debug=True
    )