import os
import json


BANK_FOLDER = "question_bank"



def check_question(q, filename):


    errors=[]


    # 題目

    if not q.get("question"):

        errors.append(
            "缺少題目"
        )



    # 選項

    for option in [
        "A",
        "B",
        "C",
        "D"
    ]:

        if (
            option not in q["options"]
            or
            not q["options"][option]
        ):

            errors.append(
                f"缺少{option}選項"
            )



    # 答案

    if not q.get("answer"):

        errors.append(
            "沒有答案"
        )


    elif q["answer"] not in [
        "A",
        "B",
        "C",
        "D"
    ]:

        errors.append(
            "答案格式錯誤"
        )


    return errors





def check_file(filepath):


    print("\n================")
    print(
        filepath
    )
    print("================")


    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as f:


        questions=json.load(f)



    ids=set()

    texts=set()


    total_error=0



    for q in questions:


        errors=check_question(
            q,
            filepath
        )


        # ID重複

        if q["id"] in ids:

            errors.append(
                "ID重複"
            )


        ids.add(
            q["id"]
        )



        # 題目重複

        if q["question"] in texts:

            errors.append(
                "題目重複"
            )


        texts.add(
            q["question"]
        )



        if errors:


            total_error+=1


            print(
                f"\n第{q['id']}題:"
            )


            for e in errors:

                print(
                    " -",
                    e
                )



    print(
        "\n總題數:",
        len(questions)
    )


    print(
        "錯誤題數:",
        total_error
    )






def main():


    for filename in os.listdir(
        BANK_FOLDER
    ):


        if filename.endswith(".json"):


            check_file(
                os.path.join(
                    BANK_FOLDER,
                    filename
                )
            )



main()