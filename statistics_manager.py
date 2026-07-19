import json
import os
from datetime import datetime


RECORD_FOLDER = "record"

STAT_FILE = os.path.join(
    RECORD_FOLDER,
    "statistics.json"
)



def load_statistics():

    if not os.path.exists(RECORD_FOLDER):

        os.makedirs(RECORD_FOLDER)


    if not os.path.exists(STAT_FILE):

        return {

            "total":0,

            "correct":0,

            "wrong":0,

            "history":[]

        }


    with open(
        STAT_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)





def save_statistics(
        data
):

    with open(
        STAT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )





def update_statistics(
        total,
        correct,
        wrong,
        bank_name=None
):


    data = load_statistics()


    data["total"] += total

    data["correct"] += correct

    data["wrong"] += wrong



    accuracy = round(
        data["correct"]
        /
        data["total"]
        *
        100,
        1
    )



    record = {

        "date":
        datetime.now().strftime(
            "%Y-%m-%d %H:%M"
        ),

        "bank":
        bank_name,

        "total":
        total,

        "correct":
        correct,

        "wrong":
        wrong,

        "accuracy":
        accuracy

    }



    data["history"].append(
        record
    )


    save_statistics(
        data
    )





def get_statistics():


    data = load_statistics()


    if data["total"] == 0:

        return {

            "total":0,

            "correct":0,

            "wrong":0,

            "accuracy":0

        }


    accuracy = round(

        data["correct"]
        /
        data["total"]
        *
        100,

        1

    )


    return {

        "total":
        data["total"],


        "correct":
        data["correct"],


        "wrong":
        data["wrong"],


        "accuracy":
        accuracy,


        "history":
        data["history"]

    }

def show_statistics():


    stats = get_statistics()


    print("""
=====================
學習紀錄
=====================
""")


    print(
        f"總作答：{stats['total']} 題"
    )


    print(
        f"答對：{stats['correct']} 題"
    )


    print(
        f"答錯：{stats['wrong']} 題"
    )


    print(
        f"正確率：{stats['accuracy']}%"
    )