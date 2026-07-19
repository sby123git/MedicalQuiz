let wrongQuestions =
JSON.parse(
    localStorage.getItem(
        "wrongQuestions"
    )
)
|| [];


let questions = [];

let current = 0;

let score = 0;

let currentBank = "";



// 載入題庫列表
fetch(
    "../question_bank/index.json"
)

.then(
    response => response.json()
)

.then(
    banks => {


        let html = "";


        banks.forEach(
            bank => {


                let count =
                wrongQuestions.filter(
                    q => q.bank === bank.file
                )
                .length;



                if(count > 0){


                    html +=
                    `
                    <option value="${bank.file}">
                    ${bank.name} (${count}題)
                    </option>
                    `;


                }


            }
        );



        document.getElementById(
            "bankSelect"
        ).innerHTML = html;



        if(html === ""){


            document.getElementById(
                "question"
            ).innerHTML =

            "目前沒有錯題";


            return;


        }



        loadWrong();


    }

);




// 切換題庫

document.getElementById(
    "bankSelect"
)
.onchange=function(){


    loadWrong();


};





// 載入錯題

function loadWrong(){


    current = 0;

    score = 0;



    currentBank =

    document.getElementById(
        "bankSelect"
    )
    .value;



    fetch(
        "../question_bank/"+currentBank
    )

    .then(
        response => response.json()
    )


    .then(
        data => {



            let ids =

            wrongQuestions

            .filter(
                q => q.bank === currentBank
            )

            .map(
                q => q.id
            );



            questions =

            data.filter(
                q => ids.includes(q.id)
            );



            if(
                questions.length === 0
            ){


                document.getElementById(
                    "question"
                ).innerHTML =

                "此題庫沒有錯題";


                document.getElementById(
                    "options"
                ).innerHTML="";


                return;


            }



            showQuestion();


        }

    );


}






// 顯示題目

function showQuestion(){


    let q =
    questions[current];



    document.getElementById(
        "question"
    ).innerHTML =


    `
    <h2>
    第 ${current+1}/${questions.length} 題
    </h2>

    <p>
    ${q.question}
    </p>
    `;



    let html="";



    for(
        let key of ["A","B","C","D"]
    ){


        html +=

        `
        <button onclick="checkAnswer('${key}')">

        ${key}. ${q.options[key]}

        </button>

        <br><br>
        `;


    }



    document.getElementById(
        "options"
    ).innerHTML = html;



    document.getElementById(
        "result"
    ).innerHTML="";


}






// 判斷答案

function checkAnswer(answer){


    let q =
    questions[current];



    if(
        answer === q.answer
    ){


        score++;


        document.getElementById(
            "result"
        ).innerHTML =


        "✔ 正確<br><br>" +

        q.explanation;



    }
    else{


        document.getElementById(
            "result"
        ).innerHTML =


        "✘ 錯誤<br><br>" +

        "正確答案：" +

        q.answer +

        "<br><br>" +

        q.explanation;



    }



}






// 下一題

document.getElementById(
    "next"
)
.onclick=function(){


    current++;



    if(
        current < questions.length
    ){


        showQuestion();


    }
    else{


        document.getElementById(
            "question"
        ).innerHTML =


        `
        <h2>
        錯題複習完成
        </h2>


        <h3>
        答對：
        ${score}/${questions.length}
        </h3>
        `;



        document.getElementById(
            "options"
        ).innerHTML="";



        document.getElementById(
            "next"
        ).style.display="none";


    }


};