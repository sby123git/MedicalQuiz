import json
import os


RECORD_FOLDER = "record"

RECORD_FILE = os.path.join(
    RECORD_FOLDER,
    "wrong_questions.json"
)



def load_wrong_questions():

    if not os.path.exists(RECORD_FOLDER):
        os.makedirs(RECORD_FOLDER)


    if not os.path.exists(RECORD_FILE):

        return []


    with open(
        RECORD_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)



def save_wrong_questions(
        wrong_questions
):


    old = load_wrong_questions()


    old_ids = {
        get_question_id(q)
        for q in old
    }


    for q in wrong_questions:

        if get_question_id(q) not in old_ids:

            old.append(q)



    with open(
        RECORD_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            old,
            f,
            ensure_ascii=False,
            indent=4
        )



def get_question_id(q):

    return (
        q["bank"]
        +
        "_"
        +
        str(q["number"])
    )



def clear_wrong_questions():

    with open(
        RECORD_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            [],
            f
        )