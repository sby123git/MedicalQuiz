import os
from convert_txt_to_json import convert_file


INPUT_FOLDER = "question_txt"

OUTPUT_FOLDER = "question_bank"



if not os.path.exists(
    OUTPUT_FOLDER
):

    os.makedirs(
        OUTPUT_FOLDER
    )



for filename in os.listdir(
    INPUT_FOLDER
):


    if not filename.endswith(".txt"):

        continue



    input_path = os.path.join(
        INPUT_FOLDER,
        filename
    )


    output_name = (
        filename
        .replace(".txt",".json")
    )


    output_path = os.path.join(
        OUTPUT_FOLDER,
        output_name
    )


    print(
        "正在處理:",
        filename
    )


    convert_file(
        input_path,
        output_path
    )



print(
    "全部完成"
)