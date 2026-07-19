from collections import defaultdict



def organize_banks(questions):

    banks = defaultdict(list)


    for q in questions:

        banks[
            q["bank"]
        ].append(q)


    return dict(banks)



def show_banks(banks):


    print("\n================")
    print("目前題庫")
    print("================")


    bank_list = list(
        banks.keys()
    )


    for i,bank in enumerate(
        bank_list,
        start=1
    ):

        print(
            f"{i}. {bank}"
            f" ({len(banks[bank])}題)"
        )


    print(
        f"\n{len(bank_list)+1}. 全部題庫混合"
    )


    print(
        "\nQ. 離開"
    )


    return bank_list



def select_bank(
        banks
):


    bank_list = show_banks(
        banks
    )


    choice=input(
        "\n請選擇："
    )


    if choice.lower()=="q":

        return None



    if not choice.isdigit():

        return None



    choice=int(choice)



    if (
        choice>=1
        and
        choice<=len(bank_list)
    ):

        return banks[
            bank_list[choice-1]
        ]



    elif choice==len(bank_list)+1:

        all_questions=[]


        for qlist in banks.values():

            all_questions.extend(
                qlist
            )


        return all_questions



    return None