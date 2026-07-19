import os
import re
import json


QUESTION_FOLDER = "question_bank"


def load_questions():

    all_questions = []

    if not os.path.exists(QUESTION_FOLDER):
        os.makedirs(QUESTION_FOLDER)
        print("已建立 question_bank 資料夾")
        return []


    for filename in os.listdir(QUESTION_FOLDER):

        if not (
            filename.endswith(".txt")
            or
            filename.endswith(".json")
        ):

            continue


        filepath = os.path.join(
            QUESTION_FOLDER,
            filename
        )


        bank_name = filename.replace(".txt","")


        if filename.endswith(".json"):


            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as f:

                json_questions=json.load(f)


            all_questions.extend(
                json_questions
            )

 
            continue



        else:


            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as f:

                content=f.read()


            questions=parse_txt(
                content,
                bank_name
            )

 
            all_questions.extend(
                questions
            )


        questions = parse_txt(
            content,
            bank_name
        )


        all_questions.extend(
            questions
        )


    return all_questions



def parse_txt(content, bank_name):

    questions=[]


    blocks = re.split(
        r"第\d+題",
        content
    )


    number = 1


    for block in blocks:

        if not block.strip():
            continue


        q = extract_question(
            block,
            bank_name,
            number
        )


        if q:
            questions.append(q)
            number += 1


    return questions



def extract_question(
        text,
        bank_name,
        number
):


    lines = [
        x.strip()
        for x in text.splitlines()
        if x.strip()
    ]


    if len(lines)<2:
        return None


    question_text = lines[0]


    options={}


    for line in lines:

        match = re.match(
            r"([ABCD])[\.．、](.*)",
            line
        )

        if match:

            options[
                match.group(1)
            ] = match.group(2)



    answer=None


    for line in lines:

        ans=re.search(
            r"答案\s*[:：]\s*([ABCD])",
            line
        )


        if ans:
            answer=ans.group(1)



    if not answer:
        return None



    return {

        "bank":bank_name,

        "number":number,

        "question":question_text,

        "A":options.get("A",""),

        "B":options.get("B",""),

        "C":options.get("C",""),

        "D":options.get("D",""),

        "answer":answer,

        "explanation":extract_explanation(lines)

    }

def extract_explanation(lines):


    start=False

    explanation=[]


    for line in lines:


        if (
            line.startswith("解析")
            or
            line.startswith("解說")
        ):

            start=True

            continue



        if start:

            if (
                line.startswith("第")
                and
                "題" in line
            ):
                break


            explanation.append(
                line
            )



    return "\n".join(
        explanation
    )