from question_loader import load_questions
from quiz_engine import run_quiz
from quiz_manager import organize_banks, select_bank
from record_manager import (
    save_wrong_questions,
    load_wrong_questions
)
from statistics_manager import (
    update_statistics,
    show_statistics
)



questions = load_questions()


if len(questions)==0:

    print(
        "沒有題庫"
    )

    exit()



banks = organize_banks(
    questions
)



while True:

    print("\n======================")
    print(" Medical Quiz System ")
    print("======================")


    print("""
1. 一般測驗

2. 錯題重練

3. 查看學習紀錄

Q. 離開
""")


    choice = input(
        "選擇："
    )


    if choice.lower() == "q":

        print("離開")

        break



    elif choice == "2":

        wrong_questions = load_wrong_questions()


        if len(wrong_questions) == 0:

            print(
                "目前沒有錯題"
            )

            continue


        print(
            f"共有 {len(wrong_questions)} 題錯題"
        )


        run_quiz(
            wrong_questions,
            len(wrong_questions)
        )


        continue


    elif choice == "3":

        show_statistics()

        input(
            "按 Enter 返回..."
        )

        continue



    elif choice == "1":


        selected = select_bank(
            banks
        )


        if selected is None:

            continue



        number = input(
            "測驗幾題？"
        )


        if not number.isdigit():

            number = 10



        result = run_quiz(
            selected,
            int(number)
        )


        save_wrong_questions(
        result["wrong"]
        )


        update_statistics(

            result["total"],

            result["correct"],

            len(result["wrong"]),

            selected[0]["bank"]

        )



    else:

        print(
            "無效選項"
        )