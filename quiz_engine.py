import random


def choose_questions(
        questions,
        number=10
):

    if number > len(questions):
        number = len(questions)


    return random.sample(
        questions,
        number
    )



def show_question(
        q,
        index,
        total
):

    print("\n")
    print("="*40)

    print(
        f"第 {index}/{total} 題"
    )

    print(
        q["question"]
    )


    print()

    for option in [
        "A",
        "B",
        "C",
        "D"
    ]:

        print(
            f"{option}. {q['options'][option]}"
        )


    print()



def check_answer(
        q,
        user_answer
):

    return (
        user_answer.upper()
        ==
        q["answer"]
    )



def run_quiz(
        questions,
        number=10
):


    quiz_questions = choose_questions(
        questions,
        number
    )


    score = 0
    total_questions = len(quiz_questions)

    wrong=[]


    for i,q in enumerate(
        quiz_questions,
        start=1
    ):


        show_question(
            q,
            i,
            number
        )


        ans=input(
            "你的答案："
        )


        ans=ans.upper().strip()



        if check_answer(
            q,
            ans
        ):


            print(
                "\n✔ 正確"
            )

            score +=1


        else:

            print(
                "\n✘ 錯誤"
            )

            print(
                "正確答案：",
                q["answer"]
            )


            wrong.append(q)

        show_explanation(q)

        input(
            "\n按 Enter 繼續..."
        )



    print("\n")
    print("================")
    print("測驗完成")
    print("================")


    print(
        f"總題數：{number}"
    )


    print(
        f"答對：{score}"
    )


    print(
        f"答錯：{number-score}"
    )


    accuracy = (
        score /
        number *
        100
    )


    print(
        f"正確率：{accuracy:.1f}%"
    )


    return {

    "wrong": wrong,

    "total": total_questions,

    "correct": score

}

def show_explanation(q):


    if q.get(
        "explanation",
        ""
    ):


        print("\n---解析---")

        print(
            q["explanation"]
        )


    else:

        print(
            "\n(此題尚無解析)"
        )