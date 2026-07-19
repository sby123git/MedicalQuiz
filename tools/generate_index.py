import os
import json


BANK_FOLDER = "question_bank"

OUTPUT_FILE = "question_bank/index.json"



def generate_index():


    index=[]


    for filename in os.listdir(BANK_FOLDER):


        # 跳過 index.json

        if filename == "index.json":

            continue



        # 只處理 json

        if not filename.endswith(".json"):

            continue



        filepath = os.path.join(
            BANK_FOLDER,
            filename
        )


        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as f:


            questions=json.load(f)



        count=len(
            questions
        )



        # 取得第一題分類

        category=""


        if count>0:

            category = questions[0].get(
                "category",
                ""
            )



        name = filename.replace(
            ".json",
            ""
        )



        index.append(

            {

                "file": filename,

                "name": name,

                "count": count,

                "category": category

            }

        )



    # 排序

    index.sort(
        key=lambda x:x["name"]
    )



    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            index,

            f,

            ensure_ascii=False,

            indent=4

        )



    print(
        "index.json 建立完成"
    )


    for item in index:

        print(
            item["name"],
            ":",
            item["count"],
            "題"
        )



if __name__=="__main__":

    generate_index()