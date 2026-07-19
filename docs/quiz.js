function saveWrongQuestion(id){


let wrong =
JSON.parse(
localStorage.getItem(
"wrongQuestions"
)
)
|| [];



let item={

bank:bank,

id:id

};



let exists =
wrong.some(
x=>
x.bank===bank &&
x.id===id
);



if(!exists){

wrong.push(item);

}



localStorage.setItem(

"wrongQuestions",

JSON.stringify(wrong)

);


}

let questions=[];

let current=0;

let score=0;



const params =
new URLSearchParams(
window.location.search
);


const bank =
params.get("bank");


const limit =
Number(
params.get("num")
);


fetch(
"../question_bank/"+bank
)

.then(
response=>{

if(!response.ok){

throw new Error(
"題庫載入失敗"
);

}

return response.json();

})

.then(
data=>{

questions=data;


shuffle();


if(
limit>0 &&
questions.length>limit
){

questions=
questions.slice(
0,
limit
);

}


if(
limit>0 &&
questions.length>limit
){

    questions =
    questions.slice(
        0,
        limit
    );

}


showQuestion();


})

.catch(
error=>{

document.getElementById(
"question"
).innerHTML=

"錯誤："+error.message;

});





function shuffle(){


questions.sort(
()=>Math.random()-0.5
);


}





function showQuestion(){


let q=
questions[current];



document.getElementById(
"question"
).innerHTML=


`

<h2>
第 ${current+1} / ${questions.length} 題
</h2>


<p>
${q.question}
</p>

`;



let html="";



for(
let option in q.options
){


html += `


<button onclick="checkAnswer('${option}')">


${option}. 
${q.options[option]}


</button>


<br>


`;


}



document.getElementById(
"options"
).innerHTML=html;



document.getElementById(
"result"
).innerHTML="";

}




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


        saveWrongQuestion(
        q.id
        );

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


document.body.innerHTML =

`

<h1>
測驗完成
</h1>


<h2>
得分：
${score}/${questions.length}
</h2>


<h2>
正確率：
${Math.round(
score/questions.length*100
)}%
</h2>


<a href="index.html">
回首頁
</a>

`;

}


};