/*
let likesLinn = 0;
let likesLina = 0;
let likesMateo = 0;

function darLikeLinn(){
    likesLinn++;
    document.getElementById("likes-linn").innerText = likesLinn;
}

function darLikeLina(){
    likesLina++;
    document.getElementById("likes-lina").innerText = likesLina;
}

function darLikeMateo(){
    likesMateo++;
    document.getElementById("likes-mateo").innerText = likesMateo;
}
*/

let buttons = document.querySelectorAll(".btn-like")
buttons.forEach(function (btn){
    btn.addEventListener("click", function(){
        this.parentElement.querySelector('span').innerText++
    })
})    