import json
import re


INPUT_FILE = "question.txt"
OUTPUT_FILE = "question.json"


CATEGORY = "general"



def convert():


    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        text=f.read()



    blocks = re.split(
        r"第\d+題",
        text
    )


    questions=[]

    number=1



    for block in blocks:


        if not block.strip():

            continue



        q = {

            "id": number,

            "category": CATEGORY,

            "question": "",

            "options": {
                "A":"",
                "B":"",
                "C":"",
                "D":""
            },

            "answer":"",

            "explanation":"",

            "tags":[],

            "image":None,

            "reference":[]

        }



        lines=[
            x.strip()
            for x in block.split("\n")
            if x.strip()
        ]



        for line in lines:



            if line.startswith("題目："):


                q["question"] = (
                    line
                    .replace("題目：","")
                    .strip()
                )



            elif line.startswith("A."):

                q["options"]["A"] = (
                    line[2:]
                    .strip()
                )


            elif line.startswith("B."):

                q["options"]["B"] = (
                    line[2:]
                    .strip()
                )


            elif line.startswith("C."):

                q["options"]["C"] = (
                    line[2:]
                    .strip()
                )


            elif line.startswith("D."):

                q["options"]["D"] = (
                    line[2:]
                    .strip()
                )


            elif line.startswith("答案："):


                q["answer"] = (
                    line
                    .replace("答案：","")
                    .strip()
                )



        questions.append(q)

        number +=1




    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            questions,

            f,

            ensure_ascii=False,

            indent=4

        )



    print(
        "完成，共",
        len(questions),
        "題"
    )



def convert_file(
        input_file,
        output_file
):

    with open(
        input_file,
        "r",
        encoding="utf-8"
    ) as f:

        text=f.read()


    blocks = re.split(
        r"第\d+題",
        text
    )


    questions=[]

    number=1


    for block in blocks:


        if not block.strip():

            continue


        q=parse_question(
            block,
            number
        )


        questions.append(q)


        number+=1



    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(
            questions,
            f,
            ensure_ascii=False,
            indent=4
        )


    print(
        "完成",
        len(questions),
        "題"
    )

def parse_question(
        block,
        number
):


    q={

        "id":number,

        "category":"",

        "question":"",

        "options":{

            "A":"",
            "B":"",
            "C":"",
            "D":""

        },

        "answer":"",

        "explanation":"",

        "tags":[],

        "image":None,

        "reference":[]

    }


    lines=[
        x.strip()
        for x in block.split("\n")
        if x.strip()
    ]


    for line in lines:


        if line.startswith("題目："):

            q["question"]=(
                line.replace(
                    "題目：",
                    ""
                )
                .strip()
            )


        elif line.startswith("A."):

            q["options"]["A"]=line[2:].strip()


        elif line.startswith("B."):

            q["options"]["B"]=line[2:].strip()


        elif line.startswith("C."):

            q["options"]["C"]=line[2:].strip()


        elif line.startswith("D."):

            q["options"]["D"]=line[2:].strip()


        elif line.startswith("答案："):

            q["answer"]=(
                line.replace(
                    "答案：",
                    ""
                )
                .strip()
            )


    return q